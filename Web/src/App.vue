<template>
  <!-- 使用 ElementPlus 的配置提供者组件，用于全局配置组件的大小和国际化 -->
	<el-config-provider :size="getGlobalComponentSize" :locale="getGlobalI18n">
		<!-- 根据主题配置中的锁屏时间判断是否显示路由视图，当锁屏时间大于 1 时显示 -->
		<router-view v-show="themeConfig.lockScreenTime > 1" />
    <!-- 根据主题配置中的锁屏状态判断是否显示锁屏组件，当锁屏开启时显示 -->
		<LockScreen v-if="themeConfig.isLockScreen" />
    <!-- 根据主题配置中的锁屏时间判断是否显示设置组件，当锁屏时间大于 1 时显示 -->
		<Setings ref="setingsRef" v-show="themeConfig.lockScreenTime > 1" />
    <!-- 根据主题配置中的锁屏状态判断是否显示关闭全屏组件，当锁屏未开启时显示 -->
		<CloseFull v-if="!themeConfig.isLockScreen" />
<!--		<Upgrade v-if="getVersion" />-->
	</el-config-provider>
</template>

<script setup lang="ts" name="app">
// 从 Vue 中导入必要的函数和工具
import { defineAsyncComponent, computed, ref, onBeforeMount, onMounted, onUnmounted, nextTick, watch, onBeforeUnmount } from 'vue';
import { useRoute } from 'vue-router';// 从 vue-router 中导入 useRoute 函数，用于获取当前路由信息
import { useI18n } from 'vue-i18n';// 从 vue-i18n 中导入 useI18n 函数，用于国际化支持
import { storeToRefs } from 'pinia';// 从 pinia 中导入 storeToRefs 函数，用于将 store 中的响应式数据转换为 ref 对象
import { useTagsViewRoutes } from '/@/stores/tagsViewRoutes';// 导入使用标签视图路由的 store
import { useThemeConfig } from '/@/stores/themeConfig';//导入使用主题配置的store
import other from '/@/utils/other';// 导入自定义的工具函数
import { Local, Session } from '/@/utils/storage';//导入本地存储和会话存储的工具
import mittBus from '/@/utils/mitt';//导入事件总线
import setIntroduction from '/@/utils/setIconfont';// 导入设置第三方图标和脚本的工

// 异步导入组件
// 导入锁屏组件
const LockScreen = defineAsyncComponent(() => import('/@/layout/lockScreen/index.vue'));
const Setings = defineAsyncComponent(() => import('/@/layout/navBars/breadcrumb/setings.vue'));// 导入设置组件
const CloseFull = defineAsyncComponent(() => import('/@/layout/navBars/breadcrumb/closeFull.vue'));// 导入关闭全屏组件
const Upgrade = defineAsyncComponent(() => import('/@/layout/upgrade/index.vue'));// 导入升级组件

// 定义变量内容
// 从 useI18n 中解构出 messages 和 locale，用于国际化消息和当前语
const { messages, locale } = useI18n();
const setingsRef = ref();// 创建一个 ref 对象，用于引用设置组件
const route = useRoute();// 获取当前路由信息
const stores = useTagsViewRoutes();// 获取标签视图路由的 store 实例
const storesThemeConfig = useThemeConfig();// 获取主题配置的 store 实例
const { themeConfig } = storeToRefs(storesThemeConfig);// 从主题配置 store 中解构出 themeConfig 对象
import websocket from '/@/utils/websocket';// 导入 WebSocket 工具
import { ElNotification } from 'element-plus';// 从 ElementPlus 中导入通知组件
// 获取版本号// 计算属性，用于判断是否有新版本需要升级
const getVersion = computed(() => {
	let isVersion = false;
    // 如果当前路由不是登录页面
	if (route.path !== '/login') {
		// @ts-ignore
     // 如果本地存储中有版本号且与当前版本号不一致，或者本地存储中没有版本号
		if ((Local.get('version') && Local.get('version') !== __VERSION__) || !Local.get('version')) isVersion = true;
	}
	return isVersion;
});
// 获取全局组件大小// 计算属性，用于获取全局组件的大小
const getGlobalComponentSize = computed(() => {
	return other.globalComponentSize();
});
// 获取全局 i18n// 计算属性，用于获取全局的国际化消息
const getGlobalI18n = computed(() => {
	return messages.value[locale.value];
});
// 设置初始化，防止刷新时恢复默认
// 在组件挂载之前执行的钩子函数
onBeforeMount(() => {
	// 设置批量第三方 icon 图标
	setIntroduction.cssCdn();
	// 设置批量第三方 js
	setIntroduction.jsCdn();
});
// 页面加载时// 在组件挂载之后执行的钩子函数
onMounted(() => {// 在下次 DOM 更新循环结束之后执行延迟回调
	nextTick(() => {
		// 监听布局配'置弹窗点击打开// 监听布局配置弹窗点击打开事件
		mittBus.on('openSetingsDrawer', () => {
			setingsRef.value.openDrawer();// 调用设置组件的 openDrawer 方法打开抽屉
		});
		// 获取缓存中的布局配置// 如果本地存储中有主题配置信息
		if (Local.get('themeConfig')) {
			storesThemeConfig.setThemeConfig({ themeConfig: Local.get('themeConfig') });// 设置主题配置信息到 store 中
			document.documentElement.style.cssText = Local.get('themeConfigStyle');// 设置文档根元素的样式
		}
		// 获取缓存中的全屏配置   // 如果会话存储中有全屏配置信息
		if (Session.get('isTagsViewCurrenFull')) {// 设置当前全屏状态到 store 中
			stores.setCurrenFullscreen(Session.get('isTagsViewCurrenFull'));
		}
	});
});
// 页面销毁时，关闭监听布局配置/i18n监听// 在组件卸载之前执行的钩子函数
onUnmounted(() => {// 移除布局配置弹窗点击打开事件的监听
	mittBus.off('openSetingsDrawer', () => {});
});
// 监听路由的变化，设置网站标题// 监听路由的变化
watch(
	() => route.path,
	() => {
		other.useTitle(); // 设置网站标题
    other.useFavicon();// 设置网站图标
    if (!websocket.websocket) {// 如果 WebSocket 连接未建立
      //websockt 模块
      try {
        websocket.init(wsReceive);
      } catch (e) {
        // 捕获并打印 WebSocket 错误信息
        console.log('websocket错误');
      }
    }
	},
	{// 深度监听
		deep: true,
	}
);

// websocket相关代码// 导入消息中心的 store
import { messageCenterStore } from '/@/stores/messageCenter';
// WebSocket 消息接收处理函数
const wsReceive = (message: any) => {
	const data = JSON.parse(message.data);// 解析接收到的消息数据
	const { unread } = data;// 从数据中解构出未读消息数量
	const messageCenter = messageCenterStore(); // 获取消息中心的 store 实例
	messageCenter.setUnread(unread); // 设置未读消息数量到 store 中
	if (data.contentType === 'SYSTEM') {// 如果消息类型为系统消息
		ElNotification({  // 显示系统消息通知
			title: '系统消息',
			message: data.content,
			type: 'success',
			position: 'bottom-right',
			duration: 5000,
		});
	}
};
onBeforeUnmount(() => {// 在组件卸载之前执行的钩子函数
	// 关闭连接
	websocket.close(); // 关闭 WebSocket 连接
});
</script>
