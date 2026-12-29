<template>
   <!-- 当用户具有指定的单个权限时，渲染插槽内容 -->
	<slot v-if="getUserAuthBtnList" />
</template>

<script setup lang="ts" name="auth">
import { computed } from 'vue';// 从 vue 库中导入 computed 函数，用于创建计算属性
import { storeToRefs } from 'pinia';// 从 pinia 库中导入 storeToRefs 函数，用于将 store 中的状态转换为响应式引用
import { useUserInfo } from '/@/stores/userInfo';// 导入 useUserInfo 函数，用于获取用户信息的 store

// 定义父组件传过来的值
const props = defineProps({
	value: {   // 定义一个名为 value 的属性，类型为字符串，默认值为空字符串
		type: String,
		default: () => '',
	},
});

// 定义变量内容// 调用 useUserInfo 函数获取用户信息的 store 实例
const stores = useUserInfo();
const { userInfos } = storeToRefs(stores);// 使用 storeToRefs 函数将 store 中的 userInfos 状态转换为响应式引用

// 获取 pinia 中的用户权限// 创建一个计算属性 getUserAuthBtnList，用于判断用户是否具有指定的单个权限
const getUserAuthBtnList = computed(() => {
   // 使用 some 方法检查用户权限列表中是否存在与传入的权限值相等的权限
	return userInfos.value.authBtnList.some((v: string) => v === props.value);
});
</script>
