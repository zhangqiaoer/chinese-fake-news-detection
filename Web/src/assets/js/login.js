import { ElMessage } from 'element-plus'
import { ref, reactive, onMounted } from 'vue';
import api from '/@/api'
import { useRouter, useRoute } from 'vue-router'

export default {
    setup() {
        // 获取路由实例
        const router = useRouter();
        // 定义登录表单数据
        const loginform = reactive({
            username: '',
            password: '',
        });
         // 定义是否记住密码的状态
        const rememberMe = ref(false);
  // 组件挂载时检查是否有记住的密码
        onMounted(() => {
            const savedRememberMe = localStorage.getItem('rememberMe');
            if (savedRememberMe) {
                rememberMe.value = JSON.parse(savedRememberMe);
                loginform.username = localStorage.getItem('username');
                loginform.password = localStorage.getItem('password');
            }
        });
   // 表单验证函数
        function verify() {
            if (loginform.username === '') {
                ElMessage({
                    message: '用户名不能为空',
                    type: 'warning',
                });
                return Promise.resolve(false);
            }

            if (loginform.password === '') {
                ElMessage({
                    message: '密码不能为空',
                    type: 'warning',
                });
                return Promise.resolve(false);
            }

            const formData = new FormData();
            formData.append('yonghuming', loginform.username);
            formData.append('mima', loginform.password);
     // 发送请求验证用户名和密码
            return api.post("/find/yonghu/", formData)
                .then(res => {
                    if (res.data.code === "1") {
                        return true;
                    } else {
                        ElMessage({
                            message: res.data.msg,
                            type: 'warning',
                        });
                        return false;
                    }
                })
                .catch(error => {
                    ElMessage({
                        message: error.message || error,
                        type: 'warning',
                    });
                    return false;
                });
        }
  // 登录函数
        const login = async () => {
            const isVerified = await verify();
            if (isVerified) {
                const formData = new FormData();
                formData.append('yonghuming', loginform.username);
                formData.append('mima', loginform.password);
           // 发送登录请求
                api.post("/login/yonghu/", formData)
                    .then(res => {
                        if (res.data.code === "0") {
                            ElMessage({
                                message: res.data.msg,
                                type: 'success',
                            });
                            localStorage.setItem('user', res.data.data)
                            localStorage.setItem('role','user')
                            if (rememberMe.value) {
                                localStorage.setItem('rememberMe', true);
                                localStorage.setItem('username', loginform.username);
                                localStorage.setItem('password', loginform.password);
                            } else {
                                localStorage.setItem('rememberMe', false);
                                localStorage.removeItem('username');
                                localStorage.removeItem('password');
                            }
                              // 登录成功后跳转到主页面
                            router.push({ name: 'main' });
                        } else {
                            ElMessage({
                                message: res.data.msg,
                                type: 'warning',
                            });
                        }
                    })
                    .catch(error => {
                        ElMessage({
                            message: error.message || error,
                            type: 'warning',
                        });
                    });
            }
        };
  // 跳转到注册页面的函数
        function toregister(page) {
            console.log(page)
            router.push({ name: 'register'});
        }

        return {
            loginform,
            rememberMe,
            login,
            toregister,
        };
    },
};
