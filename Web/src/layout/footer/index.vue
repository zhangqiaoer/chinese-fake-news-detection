<!--/**-->
<!-- * 1. 模板结构-->
<!-- */-->
<template>
	<div class="layout-footer pb5 pt2">
		<div class="layout-footer-warp">
			<!-- <div>❤️ Powered by Django-Vue3-Admin Copyright © DVAdmin团队 ❤️</div> -->
		</div>
	</div>
</template>

<script setup lang="ts" name="layoutFooter">
// 注意：即使没有逻辑代码，也需要保留script标签
// 这是因为组件缓存机制需要script标签作为标识
</script>
<!-- * 3. 样式部分-->

<style scoped lang="scss">
.layout-footer {
	width: 100%;
	display: flex;
	&-warp {
		margin: auto;
		color: var(--el-text-color-secondary);
		text-align: center;
		animation: error-num 0.3s ease;
	}
}
</style>
