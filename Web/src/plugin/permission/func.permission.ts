import XEUtils from 'xe-utils'// 导入工具库
import {BtnPermissionStore} from "/@/plugin/permission/store.permission";// 导入权限存储

export default {
  hasPermissions (value:string | string[]) {
    const BtnPermission = BtnPermissionStore().data
    if (import.meta.env.VITE_PM_ENABLED) {// 检查是否启用权限管理
      if(value instanceof Array){ // 处理数组形式的权限
        return XEUtils.includeArrays(BtnPermission, value)
      }else if(typeof value === 'string'){ // 处理字符串形式的权限
        const index = XEUtils.arrayIndexOf(BtnPermission, value)
        return index>-1?true:false
      }
     }
    return true // 如果未启用权限管理，默认返回true
  }
}
