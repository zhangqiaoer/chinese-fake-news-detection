<!-- login/login.vue - 用户登录页面 -->
<template>
  <!-- 主体部分，包含登录表单 -->
  <section class="main1">
    <!-- 网站的 Logo和标题 -->
    <div class="logo text-center">
      <h1>
        <a style="cursor: pointer;">欢迎登录</a>
      </h1>
    </div>
    <!-- 表单区域，包含用户名、密码输入框以及登录按钮 -->
    <div class="content-w3ls text-center">
      <div style="display:flex;justify-content: center;"><img src="./admin.png" alt="" class="img-responsive" /></div>
      <form @submit.prevent="login">
        <!-- 用户名输入框 -->
        <div class="wthree-field">
          <input name="text1" id="text1" type="text" v-model="loginForm.username" placeholder="用户名" required />
        </div>
        <!-- 密码输入框 -->
        <div class="wthree-field">
          <input name="password" id="myInput" type="password" v-model="loginForm.password" placeholder="密码" />
        </div>
        <!-- 登录按钮 -->
        <div class="wthree-field">
          <button class="btn">登录</button>
        </div>
        <!-- 创建新账户链接 -->
        <div class="login-bottom">
          <a style="cursor: pointer;" @click="toRegister()">创建新账户</a>
        </div>
      </form>
    </div>

  </section>
</template>

<script setup>


// 导入必要的依赖
import Cookies from 'js-cookie'; // Cookie 操作库
import { reactive, ref, onMounted } from 'vue';// Vue 组合式 API
import { useRouter } from 'vue-router';// 路由
import { ElMessage } from 'element-plus'; // Element Plus 消息提示
import axios from 'axios'; // HTTP 请求库
// 获取路由实例
const router = useRouter();
// 登录表单数据
const loginForm = reactive({
	username: '',// 用户名
	password: '',// 密码
});

// 记住我功能的状态
const rememberMe = ref(false);
// 组件挂载时执行
onMounted(() => {
   // 检查是否有保存的登录信息
	const savedRememberMe = localStorage.getItem('rememberMe');
	if (savedRememberMe) {
		rememberMe.value = localStorage.getItem('rememberMe');
		loginForm.username = localStorage.getItem('username');
		loginForm.password = localStorage.getItem('password');
	}
});

// 登录函数
const login = async () => {
   // 发送登录请求
	const res = await axios.post('/api/login/', {
		username: loginForm.username,
		password: loginForm.password,
	});
   // 处理登录响应
	if (res.data.message === '登录成功') {
		ElMessage.success('登录成功');
     // 保存用户信息到 Cookie
		Cookies.set('user', JSON.stringify(res.data.user), { expires: 3650 });
		if (rememberMe.value) {// 如果选择了记住我，保存登录信息
			localStorage.setItem('rememberMe', rememberMe.value);
			localStorage.setItem('username', loginForm.username);
			localStorage.setItem('password', loginForm.password);
		}// 登录成功后跳转到主页
		router.push({ path: '/main' });
	} else if (res.data.message === '用户不存在') {
		ElMessage.error('用户不存在');
	} else if (res.data.message === '密码错误') {
		ElMessage.error('密码错误');
	} else {
		ElMessage.error('登录失败');
	}
};

// 跳转到注册页面
const toRegister = () => {
	router.push({ path: '/register' });
};
</script>
<style scoped>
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