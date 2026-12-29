<template>
   <!-- 编辑器容器 -->
	<div class="editor-container">
    <!-- 工具栏组件 -->
		<Toolbar :editor="editorRef" :mode="mode" />
     <!-- 编辑器主体组件 -->
		<Editor
			:mode="mode"
			:defaultConfig="state.editorConfig"
			:style="{ height }"
			v-model="state.editorVal"
			@onCreated="handleCreated"
			@onChange="handleChange"
		/>
	</div>
</template>

<script setup lang="ts" name="wngEditor">
// 导入编辑器样式和必要的组件
import '@wangeditor/editor/dist/css/style.css';
import { reactive, shallowRef, watch, onBeforeUnmount } from 'vue';
import { IDomEditor } from '@wangeditor/editor';
import { Toolbar, Editor } from '@wangeditor/editor-for-vue';

// 定义父组件传过来的值// 定义组件属性
const props = defineProps({
	// 是否禁用
	disable: {// 是否禁用编辑器
		type: Boolean,
		default: () => false,
	},
	// 内容框默认 placeholder
	placeholder: {// 占位文本
		type: String,
		default: () => '请输入内容...',
	},
  // 编辑器模式（default/simple）
	mode: {
		type: String,
		default: () => 'default',
	},
	// 高度  // 编辑器高度
	height: {
		type: String,
		default: () => '310px',
	},
	// 双向绑定，用于获取 editor.getHtml()// HTML内容双向绑定
	getHtml: String,
	// 双向绑定，用于获取 editor.getText()// 纯文本内容双向绑定
	getText: String,
});

// 定义子组件向父组件传值/事件// 定义事件
const emit = defineEmits(['update:getHtml', 'update:getText']);

// 定义变量内容// 组件状态管理
const editorRef = shallowRef();// 编辑器实例引用
const state = reactive({
	editorConfig: {// 编辑器配置
		placeholder: props.placeholder,
	},
	editorVal: props.getHtml,  // 编辑器内容
});

// 编辑器回调函数// 编辑器创建完成回调
const handleCreated = (editor: IDomEditor) => {
	editorRef.value = editor;
};
// 编辑器内容改变时// 内容变化处理函数
const handleChange = (editor: IDomEditor) => {
	emit('update:getHtml', editor.getHtml());// 发送HTML内容
	emit('update:getText', editor.getText()); // 发送纯文本内容
};
// 页面销毁时// 组件销毁前清理
onBeforeUnmount(() => {
	const editor = editorRef.value;
	if (editor == null) return;
	editor.destroy();
});
// 监听是否禁用改变// 监听禁用状态变化
watch(
	() => props.disable,
	(bool) => {
		const editor = editorRef.value;
		if (editor == null) return;
		bool ? editor.disable() : editor.enable();
	},
	{
		deep: true,
	}
);
// 监听双向绑定值改变，用于回显// 监听HTML内容变化，用于回显
watch(
	() => props.getHtml,
	(val) => {
		state.editorVal = val;
	},
	{
		deep: true,
	}
);
</script>
