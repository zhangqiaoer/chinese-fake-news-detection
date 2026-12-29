
import { RouteRecordRaw } from 'vue-router';
export const dynamicRoutes: Array<RouteRecordRaw> = [
{
    path: '/',
    name: '/',
    component: () => import('/@/layout/index.vue'),
    meta: {
    isKeepAlive: true,
    },
    children: [],
},
{
    path: '/personal',
    name: 'personal',
    component: () => import('/@/views/system/personal/index.vue'),
    meta: {
    title: 'message.router.personal',
        isLink: '',
        isHide: false,
        isKeepAlive: true,
        isAffix: false,
        isIframe: false,
        icon: 'iconfont icon-gerenzhongxin',
    },
}
];

export const notFoundAndNoPower = [
];

export const staticRoutes: Array<RouteRecordRaw> = [
{
    path: '/',
    redirect: '/login',
},
{
    path: '/login',
    name: 'login',
    component: () => import('/@/views/front/login/login.vue'),
    meta: {
    title: '登录',
    }
},
{
    path: '/main',
    name: 'main',
    component: () => import('/@/views/front/main/main.vue'),
    meta: {
    title: '主页',
    },
    children: [

        {
        	path: '/main',
        	redirect: '/main-Gradio',
        },
        {
            path: '/main-Gradio',
            name: 'main-Gradio',
            component: () => import('/@/views/front/main/main_Gradio/index.vue'),
            meta: {
                title: '虚假新闻预测',
            }
        },

        {
            path: '/main-Streamlit',
            name: 'main-Streamlit',
            component: () => import('/@/views/front/main/main_Streamlit/index.vue'),
            meta: {
                title: '可视化分析',
            }
        },

    ],
},
{
    path: '/register',
    name: 'register',
    component: () => import('/@/views/front/register/register.vue'),
    meta: {
    title: '注册',
    }
},
{
    path: '/chart',
    name: 'chart',
    component: () => import('/@/views/chart/index.vue'),
    meta: {
    title: '图表',
        isReception:true,
    }
},
];
