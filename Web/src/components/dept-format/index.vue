<template>
    <!-- 显示部门格式化后的数据 -->
  <div>
    {{ data }}
  </div>
</template>
<script setup lang="ts">
// 导入必要的Vue组合式API函数和部门信息存储
import {defineProps,ref,watch} from 'vue'
import {useDeptInfoStore} from '/@/stores/modules/dept'
// 定义组件的props
const props = defineProps({
   // modelValue: 接收部门ID，可以是数字或字符串类型
  modelValue:{
    type: Number || String
  }
})
// 创建响应式数据，用于存储格式化后的部门路径
const data = ref()
// 监听modelValue的变化
watch(()=>{
  return props.modelValue
},async (newVal)=>{
    // 获取部门信息存储实例
  const deptInfoStore = useDeptInfoStore()

  // 根据部门ID获取完整的部门层级信息
  const result = await deptInfoStore.getParentDeptById(newVal)
    // 如果返回结果包含节点信息
  if(result?.nodes){
      // 用于存储格式化后的部门路径名称
    let name = ""
    console.log(result)
        // 遍历部门节点数组，构建完整的部门路径
    // 例如：总部/技术部/开发组
    result.nodes.forEach((item:any,index:number)=>{
      // 如果不是第一个部门，添加'/'分隔符
      name +=  index>0?`/${item.name}`:item.name
    })
     // 更新响应式数据
    data.value = name
  }
    // immediate: true 表示组件创建时立即执行一次
},{immediate: true} )
</script>
