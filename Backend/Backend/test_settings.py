"""Isolated API regression settings; run with --settings=Backend.test_settings.

The authentication endpoints do not depend on the Gradio model. Substitute
only its startup function so tests do not load weights or start a web server.
"""
import sys
from types import ModuleType

from .settings import *

DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}}

gradio_stub = ModuleType("App.handle.gradio_interface")
gradio_stub.run_gradio_ui = lambda: None
sys.modules["App.handle.gradio_interface"] = gradio_stub
