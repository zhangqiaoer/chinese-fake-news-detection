
import Cookies from "js-cookie";

export async function getControlRoutes_url() {
    const user = JSON.parse(Cookies.get('user'));// 从Cookie中获取用户信息
    const role = user.role  // 获取用户角色
    let url = ''
      // 根据角色类型返回不同的菜单配置文件路径
    if (role == null) {
        url = `/menus/admin-menu.json` // 管理员菜单配置
    }
    else if (role.role_name === '用户') {
        url = `/menus/user-menu.json` // 普通用户菜单配置
    }
    else {
        url = `/menus/user-menu.json` // 其他角色默认使用用户菜单
    }
    return url
}
