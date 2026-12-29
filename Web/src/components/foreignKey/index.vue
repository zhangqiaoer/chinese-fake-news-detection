<template>
<!-- 外键显示组件：用于以标签形式显示外键关联的数据 -->
  <div>
     <!-- 使用Element Plus的Tag组件显示数据，标签类型随机 -->
    <el-tag :type="randomType">{{ data }}</el-tag>
  </div>
</template>
<script lang="ts" setup>
import {watch, ref} from "vue";
// 定义组件的props
const props = defineProps({
  modelValue: String || Object,// modelValue: 可以是字符串或对象类型的值
  displayLabel: { // displayLabel: 当modelValue是对象时，指定要显示的属性名
    type:String,
    default: "" // 默认为空字符串
  }
})

// template上使用data// 用于在模板中显示的响应式数据
const data = ref()
watch(() => {
      return props.modelValue
    }, // 监听modelValue的变化，
    (value) => {  // 值变化时的处理函数
      if (typeof value === "string") { // 如果值是字符串类型，直接显示
        data.value = value
      } else if (typeof value === "object") {  // 如果值是对象类型，显示指定属性的值
        const {displayLabel} = props
        data.value = value ? value[displayLabel] : null
      } else {  // 其他类型的值，显示为null
        data.value = null
      }

    }, // 当modelValue值触发后，同步修改data.value的值
    {immediate: true} // 立即触发一次，给data赋值初始值 // immediate: true 表示组件创建时立即执行一次
)

const tagType = ['success', 'info', 'warning', 'danger']// 定义标签可用的类型
const randomType = (): string => {// 随机获取一个标签类型
  return tagType[Math.floor(Math.random() * tagType.length)];
}
</script>
