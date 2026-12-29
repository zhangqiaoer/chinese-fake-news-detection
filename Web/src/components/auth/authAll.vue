<template>
   <!-- 当用户具有所有指定的权限时，渲染插槽内容 -->
	<slot v-if="getUserAuthBtnList" />
</template>

<script setup lang="ts" name="authAll">
import { computed } from 'vue';// 从 vue 库中导入 computed 函数，用于创建计算属性
import { storeToRefs } from 'pinia';// 从 pinia 库中导入 storeToRefs 函数，用于将 store 中的状态转换为响应式引用
import { useUserInfo } from '/@/stores/userInfo';// 导入 useUserInfo 函数，用于获取用户信息的 store
import { judementSameArr } from '/@/utils/arrayOperation';// 导入 judementSameArr 函数，用于判断两个数组中的元素是否完全相同

// 定义父组件传过来的值
const props = defineProps({  // 定义一个名为 value 的属性，类型为数组，默认值为空数组
	value: {
		type: Array,
		default: () => [],
	},
});

// 定义变量内容
const stores = useUserInfo();// 调用 useUserInfo 函数获取用户信息的 store 实例
const { userInfos } = storeToRefs(stores);// 使用 storeToRefs 函数将 store 中的 userInfos 状态转换为响应式引用

// 获取 pinia 中的用户权限// 创建一个计算属性 getUserAuthBtnList，用于判断用户是否具有所有指定的权限
const getUserAuthBtnList = computed(() => {    // 调用 judementSameArr 函数，检查用户权限列表中是否包含传入的所有权限
	return judementSameArr(props.value, userInfos.value.authBtnList);
});
</script>
