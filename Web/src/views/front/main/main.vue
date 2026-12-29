
<template>
  <!-- 应用容器 -->
<div class="app-container">
    <header class="app-header">
      <!-- 头部区域 -->
        <div class="logo">
           <!-- 显示全局标题 -->
            <div class="logo-link" style="font-weight: bold">{{themeConfig.globalTitle}}</div>
        </div>
       <!-- 导航菜单 -->
        <nav class="navigation">
          <!-- 导航列表 -->
            <ul class="nav-list">
               <!-- 遍历导航项 -->
                <li v-for="item in navItems" :key="item.name" class="nav-item">
                   <!-- 导航链接，根据当前路由判断是否激活 -->
                    <router-link :to="item.path" :class="{ active: isActive(item) }" class="nav-link">{{item.meta.title}} </router-link>
                </li>
            </ul>
        </nav>
              <!-- 后台管理入口 -->
        <div class="admin-link">
            <router-link to="/home" class="admin-link-text">后台管理</router-link>
        </div>
    </header>
  <!-- 主要内容区域 -->
    <main class="content-area">

        <!-- 路由视图出口 -->
        <router-view style="margin: 20px"/>
    </main>
</div>
</template>

<script setup>
// 导入所需的 Vue 组件和工具
import { computed } from 'vue'; // 计算属性
import { useRoute } from 'vue-router';// 路由
import { storeToRefs } from 'pinia';// Pinia 状态管理
import {useThemeConfig} from '/@/stores/themeConfig'; // 主题配置
import { onMounted, reactive, ref } from 'vue'; // Vue 组合式 API
import { ElMessage, ElMessageBox } from 'element-plus'; // Element Plus 组件
import axios from 'axios';// HTTP 请求

// 获取主题配置
const storesThemeConfig = useThemeConfig();
const {themeConfig} = storeToRefs(storesThemeConfig);


// 定义导航项
const navItems = [
//8501
// { path: '/main-streamlit', name: 'streamlit', meta: {title: 'streamlit' } },
//7860
// { path: '/main-gradio', name: 'gradio', meta: {title: 'gradio' } },
{ path: '/main-Gradio', name: 'Gradio', meta: {title: '虚假新闻预测' } },
{ path: '/main-Streamlit', name: 'Streamlit', meta: {title: '可视化分析' } },

    // { path: '/main-algorithm', name: 'algorithm', meta: {title: '算法界面' } },

];

// 获取当前路由对象
const route = useRoute();

// 计算属性来判断是否为激活状态
const isActive = computed(() => (item) => {
return route.path.startsWith(item.path);
});
// 组件挂载时的生命周期钩子
onMounted(() => {

});

</script>
<style scoped>
/* 头部样式 */
.app-header {
  height: 70px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0 20px;
  background-color: #333; /* 深色背景 */
  color: #f1f1f1; /* 浅色字体 */
  font-size: 1.1rem;
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.6); /* 更加深邃的阴影效果 */
}
/* Logo链接样式 */
.logo-link {
  font-weight: bold;
  font-size: 1.4rem;
  color: #f1f1f1;
}
/* 导航列表样式 */
.nav-list {
  list-style-type: none;
  display: flex;
  margin: 0;
  padding: 0;
  font-weight: normal;
}
/* 导航项样式 */
.nav-item {
  margin-right: 20px;
}
/* 导航链接样式 */
.nav-link {
  color: #f1f1f1;
  text-decoration: none;
  transition: color 0.3s;
}
/* 导航链接悬停效果 */
.nav-link:hover {
  color: #ff9900; /* 悬停时变成橙色 */
}

.nav-link.active {
  font-weight: bold;
}
/* 后台管理链接样式 */
.admin-link-text {
  color: #ff9900;
  font-weight: bold;
  text-decoration: none;
}
/* 后台管理链接悬停效果 */
.admin-link-text:hover {
  color: #f1f1f1;
}
/* 内容区域样式 */
.content-area {
  flex-grow: 1;/* 弹性增长 */
  background-color: #f9f9f9;/* 背景色 */
  height: 90vh;/* 视口高度的90% */
  overflow-y: scroll;/* 垂直滚动 */
}
/* 全屏图片样式 */
.full-image {
  width: 100%;
  height: 100%;
  object-fit: cover; /* 保持图片比例，填满容器 */
}
</style>