/**
 * 工具栏配置文件
 * 定义编辑器工具栏的按钮和功能
 */
export const toolbarKeys = [
	'headerSelect',// 标题选择
	'blockquote',// 引用
	'|',  // 分隔符
	'bold', // 文本样式 // 粗体
	'underline',// 下划线
	'italic',// 斜体
	{  // 更多样式按钮组
		key: 'group-more-style',
		title: '更多',
		iconSvg: // SVG图标
			'<svg viewBox="0 0 1024 1024"><path d="M204.8 505.6m-76.8 0a76.8 76.8 0 1 0 153.6 0 76.8 76.8 0 1 0-153.6 0Z"></path><path d="M505.6 505.6m-76.8 0a76.8 76.8 0 1 0 153.6 0 76.8 76.8 0 1 0-153.6 0Z"></path><path d="M806.4 505.6m-76.8 0a76.8 76.8 0 1 0 153.6 0 76.8 76.8 0 1 0-153.6 0Z"></path></svg>',
		menuKeys: ['through', 'code', 'sup', 'sub', 'clearStyle'],
	},  // 颜色相关
	'color', // 文字颜色
	'bgColor',// 背景颜色
	'|', // 分隔符
	'fontSize',
	'fontFamily',
	'lineHeight',
	'|',
	'bulletedList',
	'numberedList',
	'todo',
	{ // 对齐方式按钮组
		key: 'group-justify',
		title: '对齐',
		iconSvg:
			'<svg viewBox="0 0 1024 1024"><path d="M768 793.6v102.4H51.2v-102.4h716.8z m204.8-230.4v102.4H51.2v-102.4h921.6z m-204.8-230.4v102.4H51.2v-102.4h716.8zM972.8 102.4v102.4H51.2V102.4h921.6z"></path></svg>',
		menuKeys: ['justifyLeft', 'justifyRight', 'justifyCenter', 'justifyJustify'],
	},
	{ // 缩进按钮组
		key: 'group-indent',
		title: '缩进',
		iconSvg:
			'<svg viewBox="0 0 1024 1024"><path d="M0 64h1024v128H0z m384 192h640v128H384z m0 192h640v128H384z m0 192h640v128H384zM0 832h1024v128H0z m0-128V320l256 192z"></path></svg>',
		menuKeys: ['indent', 'delIndent'],
	},
	'|', // 分隔符
	'emotion',  // 插入功能
	'insertLink',
	{ // 图片按钮组
		key: 'group-image',
		title: '图片',
		iconSvg:
			'<svg viewBox="0 0 1024 1024"><path d="M959.877 128l0.123 0.123v767.775l-0.123 0.122H64.102l-0.122-0.122V128.123l0.122-0.123h895.775zM960 64H64C28.795 64 0 92.795 0 128v768c0 35.205 28.795 64 64 64h896c35.205 0 64-28.795 64-64V128c0-35.205-28.795-64-64-64zM832 288.01c0 53.023-42.988 96.01-96.01 96.01s-96.01-42.987-96.01-96.01S682.967 192 735.99 192 832 234.988 832 288.01zM896 832H128V704l224.01-384 256 320h64l224.01-192z"></path></svg>',
		menuKeys: ['uploadImage'],
	},
	'insertTable',
	'codeBlock',
	'divider',
	'|',
	'undo',// 撤销
	'redo',// 重做
	'|',
	'fullScreen',// 全屏编辑
];
