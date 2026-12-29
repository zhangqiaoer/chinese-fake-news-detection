<template>
   <!-- 用户信息头部容器，点击触发编辑头像操作 -->
	<div class="user-info-head" @click="editCropper()">
     <!-- 显示用户头像，大小为100px，图片源来自 options.img -->
		<el-avatar :size="100" :src="options.img" />
       <!-- 编辑头像的对话框 -->
		<el-dialog :title="title" v-model="dialogVisiable" width="600px" append-to-body @opened="modalOpened"
			@close="closeDialog">
			<el-row><!-- 对话框中的行布局 -->
				<el-col class="flex justify-center">  <!-- 列布局，居中显示 -->
          <!-- 图片裁剪组件，当 visible 为 true 时显示 -->
					<vue-cropper ref="cropper" :img="options.img" :info="true" :autoCrop="options.autoCrop"
						:autoCropWidth="options.autoCropWidth" :autoCropHeight="options.autoCropHeight"
						:fixedBox="options.fixedBox" :outputType="options.outputType" @realTime="realTime"
						:centerBox="true" v-if="visible" class="cropper" />
				</el-col>
			</el-row>
			<br /> <!-- 操作按钮的行布局 -->
			<el-row class="flex justify-center">
				<el-col :lg="2" :md="2"> <!-- 选择图片的上传按钮 -->
					<el-upload action="#" :http-request="requestUpload" :show-file-list="false"
						:before-upload="beforeUpload">
						<el-button type="success">
							选择
							<el-icon class="el-icon--right">
								<Plus />
							</el-icon>
						</el-button>
					</el-upload>
				</el-col>
        <!-- 向左旋转图片的按钮 -->
				<el-col :lg="{ span: 1, offset: 2 }" :md="2">
					<el-button icon="RefreshLeft" @click="rotateLeft()"></el-button>
				</el-col>
        <!-- 向右旋转图片的按钮 -->
				<el-col :lg="{ span: 1, offset: 2 }" :md="2">
					<el-button icon="RefreshRight" @click="rotateRight()"></el-button>
				</el-col>
        <!-- 上传图片的按钮 -->
				<el-col :lg="{ span: 2, offset: 2 }" :md="2">
					<el-button type="primary" @click="uploadImg()">更新头像</el-button>
				</el-col>
			</el-row>
		</el-dialog>
	</div>
</template>

<script setup>
import 'vue-cropper/dist/index.css';// 引入图片裁剪组件的样式
import { VueCropper } from 'vue-cropper';// 引入 VueCropper 组件
// 引入 Vue 的相关函数
import { getCurrentInstance, nextTick, reactive, ref, computed, onMounted, defineExpose } from 'vue';
import { base64ToFile } from '/@/utils/tools';// 引入将 base64 转换为文件的工具函数
// const userStore = useUserInfo();
const { proxy } = getCurrentInstance();// 获取当前组件实例

const open = ref(false);// 定义是否打开裁剪框的状态
const visible = ref(false);// 定义图片裁剪组件是否可见的状态
const title = ref('Modify your Avater');// 定义对话框的标题
const emit = defineEmits(['uploadImg']);// 定义子组件向父组件触发的事件
const props = defineProps({// 定义父组件传递过来的属性
	modelValue: { // 对话框是否可见的双向绑定属性
		type: Boolean,
		default: false,
		required: true,
	},
});
const dialogVisiable = computed({// 定义对话框可见性的计算属性，实现双向绑定
	get() {
		return props.modelValue;
	},
	set(newVal) {
		emit('update:modelValue', newVal);
	},
});

//图片裁剪数据// 定义图片裁剪的配置选项
const options = reactive({
	// img:JSON.parse(localStorage.getItem(user)).touxiang,
	// img: userStore.userInfos.avatar, // 裁剪图片的地址
	fileName: '',
	autoCrop: true, // 是否默认生成截图框
	autoCropWidth: 200, // 默认生成截图框宽度
	autoCropHeight: 200, // 默认生成截图框高度
	fixedBox: true, // 固定截图框大小 不允许改变
	outputType: 'png', // 默认生成截图为PNG格式
});

/** 编辑头像 */
function editCropper() {
	dialogVisiable.value = true;
}
/** 打开弹出层结束时的回调 */
function modalOpened() {
	nextTick(() => {
		visible.value = true;
	});
}
/** 覆盖默认上传行为 */
function requestUpload() { }
/** 向左旋转 */
function rotateLeft() {
	proxy.$refs.cropper.rotateLeft();
}
/** 向右旋转 */
function rotateRight() {
	proxy.$refs.cropper.rotateRight();
}
/** 图片缩放 */
function changeScale(num) {
	num = num || 1;
	proxy.$refs.cropper.changeScale(num);
}
/** 上传预处理 */
/**
 * 上传预处理，检查文件类型并读取文件为 base64 格式
 * @param file 上传的文件
 */
function beforeUpload(file) {
	if (file.type.indexOf('image/') == -1) { // 检查文件类型是否为图片
		proxy.$modal.msgError('文件格式错误，请上传图片类型,如：JPG，PNG后缀的文件。');
	} else {
		const reader = new FileReader(); // 创建文件读取器
		reader.readAsDataURL(file); // 读取文件为 base64 格式
		reader.onload = () => {// 文件读取完成后的回调
			options.img = reader.result;// 设置裁剪图片的地址
			options.fileName = file.name; // 设置文件名
		};
	}
}
/**
 * 上传图片，获取裁剪后的图片数据并压缩，然后触发上传事件
 */
function uploadImg() {
	// 获取截图的 base64 数据
	proxy.$refs.cropper.getCropData((data) => {
		let img = new Image();  // 创建图片对象
		img.src = data; // 设置图片源
		img.onload = async () => { // 图片加载完成后的回调
			let _data = compress(img);// 压缩图片
			const imgFile = base64ToFile(_data, options.fileName); // 将 base64 数据转换为文件对象
			emit('uploadImg', imgFile);  // 触发上传图片事件
		};
	});
}
// 压缩图片
function compress(img) {
	let canvas = document.createElement('canvas');  // 创建画布元素
	let ctx = canvas.getContext('2d');  // 获取画布的 2D 上下文
	// let initSize = img.src.length;
	let width = img.width; // 获取图片的宽度
	let height = img.height;// 获取图片的高度
	canvas.width = width;  // 设置画布的宽度
	canvas.height = height; // 设置画布的高度
	// 铺底色
	ctx.fillStyle = '#fff';
	ctx.fillRect(0, 0, canvas.width, canvas.height);
	ctx.drawImage(img, 0, 0, width, height);// 在画布上绘制图片
  // 进行压缩，将图片转换为 JPEG 格式，质量为 0.8
	let ndata = canvas.toDataURL('image/jpeg', 0.8);
	return ndata;
}

/** 关闭窗口 */
function closeDialog() {
	options.visible = false;// 隐藏图片裁剪组件
	// options.img = userStore.userInfos.avatar;
}
/**
 * 更新头像
 * @param img 新的头像图片地址
 */
const updateAvatar = (img) => {
	options.img = img;  // 设置新的头像图片地址
};
// 暴露 updateAvatar 方法给父组件使用
defineExpose({
	updateAvatar,
});
</script>

<style lang="scss" scoped>
/* 用户信息头部容器样式 */
.user-info-head {
	position: relative;
	display: inline-block;
	height: 120px;
}
/* 鼠标悬停时显示修改提示 */
.user-info-head:hover:after {
	content: 'Modify your Avater';
	position: absolute;
	text-align: center;
	left: 0;
	right: 0;
	top: 0;
	bottom: 0;
	color: #000000;
	font-size: 20px;
	font-style: normal;
	cursor: pointer;
	line-height: 110px;
}
/* 图片裁剪组件样式 */
.cropper {
	height: 400px;
	width: 400px;
}
</style>
