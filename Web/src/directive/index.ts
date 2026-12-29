import type { App } from 'vue';
import { authDirective } from '/@/directive/authDirective';
import { wavesDirective, dragDirective } from '/@/directive/customDirective';
import {resizeObDirective} from '/@/directive/sizeDirective'
/**
 * 导出指令方法：v-xxx
 * @methods authDirective 用户权限指令，用法：v-auth
 * @methods wavesDirective 按钮波浪指令，用法：v-waves
 * @methods dragDirective 自定义拖动指令，用法：v-drag
 */
export function directive(app: App) {
	// 用户权限指令
	authDirective(app);// 注册权限指令
	// 按钮波浪指令
	wavesDirective(app);// 注册波浪效果指令
	// 自定义拖动指令
	dragDirective(app);// 注册拖拽指令
	//  监听窗口大小变化
	resizeObDirective(app)// 注册大小监听指令
}
