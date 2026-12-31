import io
import json
from contextlib import redirect_stdout, redirect_stderr
from unittest.mock import mock_open, patch

from django.contrib.auth.hashers import check_password, make_password
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient

from .models import Profile, Role
from .serializers import UserLoginSerializer


class PasswordPrivacyTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.role = Role.objects.create(id=1, role_name="Regression test")
        self.old_password = "test-only-old-pass-123"
        self.new_password = "test-only-new-pass-456"
        self.user = Profile.objects.create(
            username="test-user", role=self.role,
            password=make_password(self.old_password),
        )

    def post_without_credential_logging(self, url, payload):
        stdout, stderr = io.StringIO(), io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            response = self.client.post(url, payload, format="json")
        self.assertEqual(stdout.getvalue(), "")
        self.assertNotIn(self.old_password, stderr.getvalue())
        self.assertNotIn(self.new_password, stderr.getvalue())
        return response

    def test_registration_has_no_password_in_response_or_stdout(self):
        response = self.post_without_credential_logging(
            reverse("register"), {"username": "new-user", "password": self.new_password}
        )
        self.assertEqual(response.status_code, 201)
        self.assertNotIn("password", response.data["user"])
        registered = Profile.objects.get(username="new-user")
        self.assertTrue(check_password(self.new_password, registered.password))

    def test_login_has_no_password_in_response_or_exported_json(self):
        # The existing login implementation writes a user-info JSON file.
        # Intercept that write so tests cannot overwrite a real user's file.
        with patch("App.views.open", mock_open(), create=True) as outfile:
            response = self.post_without_credential_logging(
                reverse("login"), {"username": self.user.username, "password": self.old_password}
            )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["message"], "登录成功")
        self.assertNotIn("password", response.data["user"])
        rendered = "".join(call.args[0] for call in outfile().write.call_args_list)
        self.assertNotIn("password", json.loads(rendered))

    def test_incorrect_login_does_not_print_password(self):
        response = self.post_without_credential_logging(
            reverse("login"), {"username": self.user.username, "password": self.new_password}
        )
        self.assertEqual(response.data["message"], "密码错误")

    def test_password_change_does_not_print_password_or_hash(self):
        response = self.post_without_credential_logging(
            reverse("setting-password"),
            {"id": self.user.id, "oldPassword": self.old_password, "newPassword": self.new_password},
        )
        self.assertEqual(response.status_code, 200)
        self.user.refresh_from_db()
        self.assertTrue(check_password(self.new_password, self.user.password))
        self.assertFalse(check_password(self.old_password, self.user.password))

    def test_wrong_old_password_does_not_print_or_change_password(self):
        response = self.post_without_credential_logging(
            reverse("setting-password"),
            {"id": self.user.id, "oldPassword": self.new_password, "newPassword": self.old_password},
        )
        self.assertEqual(response.status_code, 401)
        self.user.refresh_from_db()
        self.assertTrue(check_password(self.old_password, self.user.password))

    def test_profile_retrieve_list_and_search_omit_password(self):
        detail = self.client.get(reverse("profile-detail", args=[self.user.id]))
        listing = self.client.get(reverse("profile-list"))
        search = self.client.post("/search/profile/", {"username": self.user.username}, format="json")
        for response in (detail, listing, search):
            self.assertEqual(response.status_code, 200)
        self.assertNotIn("password", detail.data)
        for response in (listing, search):
            self.assertTrue(response.data["results"])
            for profile in response.data["results"]:
                self.assertNotIn("password", profile)

    def test_login_serializer_accepts_but_never_represents_password(self):
        serializer = UserLoginSerializer(data={"username": self.user.username, "password": self.old_password})
        self.assertTrue(serializer.is_valid(), serializer.errors)
        self.assertEqual(serializer.validated_data["password"], self.old_password)
        self.assertNotIn("password", serializer.data)
