<template>
	<slot v-if="getUserAuthBtnList" />
</template>

<script setup lang="ts" name="auths">
import { computed } from 'vue';
import { storeToRefs } from 'pinia';
import { useUserInfo } from '/@/stores/userInfo';

// 定义父组件传过来的值
const props = defineProps({
	value: {
		type: Array,
		default: () => [],
	},
});

// 定义变量内容
const stores = useUserInfo();
const { userInfos } = storeToRefs(stores);

// 获取 pinia 中的用户权限
const getUserAuthBtnList = computed(() => {
	let flag = false;    // 初始化一个标志变量，用于记录是否找到匹配的权限
	userInfos.value.authBtnList.map((val: string) => {  // 遍历用户的权限列表
		props.value.map((v) => {   // 遍历传入的权限列表
			if (val === v) flag = true;       // 如果用户权限列表中的某个权限与传入的权限列表中的某个权限相等
		});  // 将标志变量设置为 true
	});
	return flag;   // 返回标志变量的值
});
</script>
