<!-- 用户注册页面 -->
<template>
    <!-- 主体部分，包含登录表单 -->
    <section class="main1">
        <!-- 网站的 Logo和标题 -->
        <div class="logo text-center">
            <h1>
                <a style="cursor: pointer;">欢迎注册</a>
            </h1>
        </div>
        <!-- 表单区域，包含用户名、密码输入框以及登录按钮 -->
        <div class="content-w3ls text-center">
          <div style="display:flex;justify-content: center;"><img src="./admin.png" alt="" class="img-responsive" /></div>
          <!-- 注册表单，阻止默认提交行为 -->
            <form @submit.prevent="register">
                <!-- 用户名输入框 -->
                <div class="wthree-field">
                    <input name="text1" id="text1" type="text" v-model="registerForm.username" placeholder="用户名"
                        required />
                </div>
                <!-- 密码输入框 -->
                <div class="wthree-field">
                    <input name="password" id="myInput" type="password" v-model="registerForm.password" placeholder="密码" />
                </div>
                <!-- 确认密码输入框 -->
                <div class="wthree-field">
                    <input type="password" v-model="registerForm.password2" placeholder="再次输入密码" />
                </div>
                <!-- 登录按钮 -->
                <div class="wthree-field">
                    <button class="btn">注册</button>
                </div>
                <!-- 创建新账户链接 --><!-- 返回登录链接 -->
                <div class="login-bottom">
                    <a style="cursor: pointer;" @click="toLogin()">返回登录</a>
                </div>
            </form>
        </div>

    </section>
</template>



<script setup>
// 导入所需的 Vue 和第三方库
import { reactive } from 'vue'; // 用于创建响应式数据
import { useRouter } from 'vue-router';// 用于路由导航
import axios from 'axios';// 用于发送 HTTP 请求
import { ElMessage } from 'element-plus'; // 用于显示消息提示
// 获取路由实例
const router = useRouter();
// 创建响应式的注册表单数据
const registerForm = reactive({
	username: '',
	password: '',
	password2: '',
});
// 检查用户名是否已存在
const checkUsername = async (username) => {
	const res = await axios.post('/api/check-username/', { username: username });
	return res.data.message;
};
// 注册处理函数
const register = async () => {
  // 检查两次输入的密码是否一致
	if (registerForm.password !== registerForm.password2) {
		ElMessage.error('两次输入密码不一致');
		return;
	}
  // 检查用户名是否已存在
	const usernameExists = await checkUsername(registerForm.username);
	if (usernameExists) {
		ElMessage.error('用户名已存在。请选择其他用户名。');
		return;
	}
      // 发送注册请求
	const res = await axios.post('/api/register/', {
		username: registerForm.username,
		password: registerForm.password,
	});
// 处理注册结果
	if (res.data.message === '用户注册成功') {
		ElMessage.success('注册成功');
		toLogin(); // 注册成功后跳转到登录页
	} else {
		ElMessage.success('注册失败');
	}
};
// Redirect to login page
const toLogin = () => {
  // 跳转到登录页面
	router.push({ path: '/login' });
};
</script>

<style scoped>
/* 基础样式设置 */
/* 重置代码，设置滚动行为 */
html {
    scroll-behavior: smooth;
}

/* 基本样式，移除边距和内边距，定义字体颜色 */
body,
html {
    margin: 0;
    padding: 0;
    color: #585858;
}

/* 通用样式，设置盒模型和字体 */
* {
    box-sizing: border-box;
    font-family: 'Noto Sans JP', sans-serif;
}

/* 容器样式，确保内容在不同屏幕尺寸下居中 */
.wrapper {
    width: 100%;
    padding-right: 15px;
    padding-left: 15px;
    margin-right: auto;
    margin-left: auto;
}

/* 设置不同屏幕尺寸的最大宽度 */
@media (min-width: 576px) {
    .wrapper {
        max-width: 540px;
    }
}

@media (min-width: 768px) {
    .wrapper {
        max-width: 720px;
    }
}

@media (min-width: 992px) {
    .wrapper {
        max-width: 960px;
    }
}

@media (min-width: 1200px) {
    .wrapper {
        max-width: 1140px;
    }
}

/* 主体样式，背景图片和布局 */
.main1 {
  background: linear-gradient(rgba(0, 0, 0, 0.5), rgba(0, 0, 0, 0.5)), url('./bg.jpg');
  background-size: cover;
  background-position: bottom;
  background-repeat: no-repeat;
  min-width: 100vw;
  min-height: 100vh;
  padding: 2em 0;
  display: grid;
  align-items: center;
}


/* 半透明黑色覆盖层 */
/* .main:before {
      position: absolute;
      content: '';
      top: 0;
      left: 0;
      bottom: 0;
      right: 0;
      background: rgba(0, 0, 0, 0.6);
    } */

/* 中心对齐文本 */
.text-center {
    text-align: center;
}

/* 表单内容样式 */
.content-w3ls {
    margin: 2em auto;
    padding: 2em 2em;
}

/* 表单顶部头像样式 */
.content-w3ls img {
    margin-bottom: 2em;
    border-radius: 50%;
    width: 64px;
    height: 64px;
    background: #fff;
    padding: 14px;
}

/* Logo 文字样式 */
.logo h1 a {
    font-size: 42px;
    color: #fff;
    text-transform: capitalize;
    font-weight: 700;
}

/* 输入框样式 */
.wthree-field {
    margin-bottom: 14px;
}

.wthree-field input {
    padding: 14px 30px;
    font-size: 16px;
    color: #999;
    border: 1px solid #e1e1e1;
    background: #fff;
    width: 100%;
    border-radius: 35px;
}

/* 按钮样式 */
.wthree-field button.btn {
    background: #EA4C89;
    border: none;
    color: #fff;
    padding: 14px;
    font-size: 16px;
    width: 100%;
    border-radius: 35px;
    cursor: pointer;
    transition: 0.5s all;
}

/* 按钮悬停效果 */
.wthree-field button.btn:hover {
    background: #de3d7b;
}

/* 链接样式 */
.login-bottom a {
    font-size: 16px;
    color: #fff;
}

/* 页脚文字样式 */
.copyright p {
    color: #fff;
    text-align: center;
}

/* 链接悬停效果 */
.copyright p a:hover,
.login-bottom a:hover {
    color: #EA4C89;
}
</style>