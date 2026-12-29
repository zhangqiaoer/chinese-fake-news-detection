import { createApp } from 'vue';// 从 'vue' 包中导入 createApp 函数，用于创建 Vue 应用实例
import App from './App.vue';// 导入根组件 App.vue，它是整个应用的根节点
import router from './router';// 导入路由实例，用于实现单页面应用的路由功能
import { directive } from '/@/directive/index';// 导入自定义指令函数，用于注册全局自定义指令
import { i18n } from '/@/i18n';// 导入国际化实例，用于实现应用的多语言支持
import other from '/@/utils/other';// 导入其他工具函数或配置
import '/@/assets/style/tailwind.css'; // 先引入tailwind css, 以免element-plus冲突// 引入 Tailwind CSS 样式文件，Tailwind 是一个实用类优先的 CSS 框架
import ElementPlus from 'element-plus';// 导入 ElementPlus 组件库，ElementPlus 是基于 Vue 3 的 UI 组件库
import 'element-plus/dist/index.css';// 引入 ElementPlus 的 CSS 样式文件
import '/@/theme/index.scss';// 引入自定义主题样式文件
import mitt from 'mitt';// 导入 mitt 库，用于实现事件总线，方便组件间通信
import VueGridLayout from 'vue-grid-layout';// 导入 VueGridLayout 组件，用于实现网格布局
import piniaPersist from 'pinia-plugin-persist';// 导入 pinia 的持久化插件，用于将 pinia 状态持久化到本地存储
// @ts-ignore
// 导入 fastCrud 配置，fastCrud 是一个快速搭建 CRUD 界面的库
// @ts-ignore 用于忽略 TypeScript 类型检查错误
import fastCrud from './settings.ts';
import pinia from './stores';// 导入 pinia 实例，pinia 是 Vue 3 的状态管理库
import {RegisterPermission} from '/@/plugin/permission/index';// 导入权限注册函数，用于注册权限指令和权限判断函数
// @ts-ignore
import eIconPicker, { iconList, analyzingIconForIconfont } from 'e-icon-picker';// 导入 e-icon-picker 组件和相关配置，用于图标选择
import 'e-icon-picker/icon/default-icon/symbol.js'; //基本彩色图标库
import 'e-icon-picker/index.css'; // 基本样式，包含基本图标
import 'font-awesome/css/font-awesome.min.css';// 引入 Font Awesome 图标库的 CSS 样式
import elementPlus from 'e-icon-picker/icon/ele/element-plus.js'; //element-plus的图标
import fontAwesome470 from 'e-icon-picker/icon/fontawesome/font-awesome.v4.7.0.js'; //fontAwesome470的图标
import eIconList from 'e-icon-picker/icon/default-icon/eIconList.js';// 引入 e-icon-picker 的默认图标列表
import iconfont from '/@/assets/iconfont/iconfont.json'; //引入json文件// 引入自定义图标字体的 JSON 文件
import '/@/assets/iconfont/iconfont.css'; //引入css// 引入自定义图标字体的 CSS 样式

import Particles from 'particles.vue3'// 导入 particles.vue3 组件，用于实现粒子特效
// 自动注册插件
import VXETable from 'vxe-table'// 自动注册 VXETable 组件，VXETable 是一个功能强大的表格组件库
import 'vxe-table/lib/style.css'// 引入 VXETable 的 CSS 样式文件

import '/@/assets/style/reset.scss';// 引入自定义的重置样式文件
import 'element-tree-line/dist/style.css'// 引入 element-tree-line 组件的 CSS 样式文件

let forIconfont = analyzingIconForIconfont(iconfont); //解析class// 解析自定义图标字体的 JSON 文件，生成图标列表
iconList.addIcon(forIconfont.list); // 添加iconfont dvadmin3的icon// 将解析后的图标列表添加到 e-icon-picker 的图标列表中
iconList.addIcon(elementPlus); // 添加element plus的图标// 添加 ElementPlus 的图标到 e-icon-picker 的图标列表中
iconList.addIcon(fontAwesome470); // 添加fontAwesome 470版本的图标// 添加 Font Awesome 4.7.0 版本的图标到 e-icon-picker 的图标列表中

let app = createApp(App);// 创建 Vue 应用实例，传入根组件 App

// 使用 e-icon-picker 插件，并进行相关配置
app.use(eIconPicker, {
	addIconList: eIconList, //全局添加图标
	removeIconList: [], //全局删除图标
	zIndex: 3100, //选择器弹层的最低层,全局配置
});

pinia.use(piniaPersist);// 为 pinia 实例使用持久化插件
directive(app);// 注册全局自定义指令
other.elSvg(app);// 调用其他工具函数或配置

// 使用 VXETable 组件库
app.use(VXETable)
app.use(pinia)    // 使用 pinia 状态管理库
	.use(router)   // 使用路由实例
	.use(ElementPlus, { i18n: i18n.global.t }) // 使用 ElementPlus 组件库，并传入国际化函数
	.use(i18n)  // 使用国际化实例
	.use(VueGridLayout) // 使用 VueGridLayout 组件
	.use(fastCrud)// 使用 fastCrud 配置
	.use(Particles)// 使用 particles.vue3 组件
	.mount('#app'); // 将应用挂载到 id 为 'app' 的 DOM 元素上

app.config.globalProperties.mittBus = mitt();// 在应用的全局属性中添加事件总线实例
