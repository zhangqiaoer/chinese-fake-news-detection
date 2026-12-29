<template>
   <!-- 外层容器 -->
	<div>
    <!-- 定义一个对话框组件，标题为“更换头像”，通过 v-model 绑定对话框的显示与隐藏状态 -->
		<el-dialog title="更换头像" v-model="state.isShowDialog" width="769px">
			<!-- 裁剪区域的容器 -->
      <div class="cropper-warp">
				<!-- 裁剪区域的左侧部分，用于显示原始图片 -->
        <div class="cropper-warp-left">
					 <!-- 显示原始图片，图片源由 state.cropperImg 提供 -->
          <img :src="state.cropperImg" class="cropper-warp-left-img" />
				</div>
				<!-- 裁剪区域的右侧部分，用于显示裁剪后的图片预览 -->
        <div class="cropper-warp-right">
					<!-- 裁剪区域的右侧部分，用于显示裁剪后的图片预览 -->
          <div class="cropper-warp-right-title">预览</div>
					<!-- 第一个预览项，显示 100x100 尺寸的裁剪后图片 -->
          <div class="cropper-warp-right-item">
						<div class="cropper-warp-right-value">
							<!-- 显示裁剪后的图片，图片源由 state.cropperImgBase64 提供 -->
              <img :src="state.cropperImgBase64" class="cropper-warp-right-value-img" />
						</div>
             <!-- 显示预览图片的尺寸 -->
						<div class="cropper-warp-right-label">100 x 100</div>
					</div>
           <!-- 第二个预览项，显示 50x50 尺寸的裁剪后图片 -->
					<div class="cropper-warp-right-item">
						<div class="cropper-warp-right-value">
						<!-- 显示裁剪后的图片，添加了 cropper-size 类以调整尺寸 -->
							<img :src="state.cropperImgBase64" class="cropper-warp-right-value-img cropper-size" />
						</div>
						<!-- 显示预览图片的尺寸 -->
            <div class="cropper-warp-right-label">50 x 50</div>
					</div>
				</div>
			</div>
       <!-- 对话框的底部插槽，用于放置操作按钮 -->
			<template #footer>
				<span class="dialog-footer">
          <!-- 取消按钮，点击触发 onCancel 方法 -->
					<el-button @click="onCancel" size="default">取 消</el-button>
					<!-- 更换按钮，点击触发 onSubmit 方法 -->
          <el-button type="primary" @click="onSubmit" size="default">更 换</el-button>
				</span>
			</template>
		</el-dialog>
	</div>
</template>

<script setup lang="ts" name="cropper">
import { reactive, nextTick } from 'vue';// 引入 Vue 的 reactive 和 nextTick 函数
import Cropper from 'cropperjs';// 引入 Cropperjs 图片裁剪库
import 'cropperjs/dist/cropper.css';// 引入 Cropperjs 的 CSS 样式

// 定义变量内容// 使用 reactive 定义响应式状态对象
const state = reactive({
	isShowDialog: false, // 对话框的显示与隐藏状态
	cropperImg: '',  // 原始图片的 URL
	cropperImgBase64: '',// 裁剪后图片的 Base64 编码
	cropper: '' as RefType, // Cropperjs 实例
});

// 打开弹窗
/**
 * 打开对话框并初始化裁剪器
 * @param imgs 原始图片的 URL
 */
const openDialog = (imgs: string) => {
	state.cropperImg = imgs;// 设置原始图片的 URL
	state.isShowDialog = true;// 显示对话框
	nextTick(() => { // 等待下一个 DOM 更新周期后初始化裁剪器
		initCropper();
	});
};
// 关闭弹窗
const closeDialog = () => {
	state.isShowDialog = false;   // 隐藏对话框
};
// 取消取消操作，调用 closeDialog 方法关闭对话框
const onCancel = () => {
	closeDialog();
};
// 更换更换操作，暂时未实现具体逻辑
const onSubmit = () => {
	// state.cropperImgBase64 = state.cropper.getCroppedCanvas().toDataURL('image/jpeg');
};
// 初始化cropperjs图片裁剪
const initCropper = () => {
    // 获取显示原始图片的 DOM 元素
	const letImg = <HTMLImageElement>document.querySelector('.cropper-warp-left-img');
	  // 创建 Cropperjs 实例
  state.cropper = new Cropper(letImg, {
		viewMode: 1, // 视图模式，1 表示限制裁剪框在图片内部
		dragMode: 'none', // 拖动模式，'none' 表示禁止拖动图片
		initialAspectRatio: 1, // 初始裁剪框的宽高比
		aspectRatio: 1, // 裁剪框的宽高比
		preview: '.before',  // 预览容器的选择器
		background: false,// 是否显示背景网格
		autoCropArea: 0.6, // 初始裁剪区域的大小，范围为 0 到 1
		zoomOnWheel: false, // 是否允许通过鼠标滚轮缩放图片
		crop: () => { // 裁剪事件的回调函数，每次裁剪时更新裁剪后图片的 Base64 编码
			state.cropperImgBase64 = state.cropper.getCroppedCanvas().toDataURL('image/jpeg');
		},
	});
};

// 暴露变量// 暴露 openDialog 方法，供父组件调用
defineExpose({
	openDialog,
});
</script>

<style scoped lang="scss">
/* 裁剪区域的容器样式 */
.cropper-warp {
	display: flex;
      /* 左侧裁剪区域样式 */
	.cropper-warp-left {
		position: relative;
		display: inline-block;
		height: 350px;
		flex: 1;
		border: 1px solid var(--el-border-color);
		background: var(--el-color-white);
		overflow: hidden;
		background-repeat: no-repeat;
		cursor: move;
		border-radius: var(--el-border-radius-base);
      /* 原始图片样式 */
		.cropper-warp-left-img {
			width: 100%;
			height: 100%;
		}
	}
     /* 右侧预览区域样式 */
	.cropper-warp-right {
		width: 150px;
		height: 350px;
      /* 预览区域标题样式 */
		.cropper-warp-right-title {
			text-align: center;
			height: 20px;
			line-height: 20px;
		}
    /* 预览项样式 */
		.cropper-warp-right-item {
			margin: 15px 0;
      /* 预览图片容器样式 */
			.cropper-warp-right-value {
				display: flex;
          /* 预览图片样式 */
				.cropper-warp-right-value-img {
					width: 100px;
					height: 100px;
					border-radius: var(--el-border-radius-circle);
					margin: auto;
				}
          /* 50x50 尺寸预览图片样式 */
				.cropper-size {
					width: 50px;
					height: 50px;
				}
			}
       /* 预览图片尺寸标签样式 */
			.cropper-warp-right-label {
				text-align: center;
				font-size: 12px;
				color: var(--el-text-color-primary);
				height: 30px;
				line-height: 30px;
			}
		}
	}
}
</style>
