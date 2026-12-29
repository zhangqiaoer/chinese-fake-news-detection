<template>
  <!-- 基于el-select-v2的自定义下拉选择组件 -->
  <el-select-v2
      v-model="data"
      :options="options"
      style="width: 100%;"
      :clearable="true"
      :props="selectProps"
      @change="onDataChange"

  />
</template>
<script lang="ts" setup>
// 导入所需的Vue组合式API和工具函数
import {ref, defineComponent, watch, computed, toRefs, toRaw, onMounted} from 'vue'
import {useUi} from "@fast-crud/fast-crud";// 导入FastCrud UI工具
import {request} from "/@/utils/service";// 导入请求工具
// 定义组件的props
const props = defineProps({
  dict: { // 接收来自FastCrud配置中的dict数据// 字典配置，包含url、label、value等信息
    type: Array,
    required: true,
  },
  modelValue: {}// v-model绑定值
})
// 定义组件事件
const emit = defineEmits(['update:modelValue'])
// 获取数据// 用于存储从后端获取的数据列表
const dataList = ref([])
// 获取数据的函数
function getData(params) {
  request({
    url: props.dict.url,
    params: params
  }).then(res => {
    dataList.value = res.data
  })

}

// template上使用data// 选中的值，用于v-model绑定
const data = ref()
// const data = computed({
//   get: () => {
//     console.log("有默认值", props.modelValue)
//     //getData({id:props.modelValue})
//
//     console.log(11, dataList)
//     // const {data} = res
//     // console.log("get",data[0][selectProps.value.label])
//     if (dataList && dataList.length === 1) {
//       return dataList[0][selectProps.value.value]
//     } else {
//       // console.log("aa",res.data)
//       return props.modelValue
//     }
//     // return props.modelValue
//   },
//   set: (val) => {
//     //data.value =  val
//     return val
//   }
// })
// 下拉选项数据
const options = ref([])
// 选择器的配置项，定义label和value的字段名
const selectProps = ref({
  label: 'label',// 显示文本的字段
  value: 'value'// 值的字段
})
watch(// 监听modelValue的变化
    () => {
      return props.modelValue
    },      // 当modelValue变化时，请求获取对应的数据
    (value) => {
      // data.value = value
      request({
        url: props.dict.url,
        params: {
          id: props.modelValue
        }
      }).then(res => {
        const dataList = res.data
        console.log(dataList)
        if (dataList && dataList.length === 1) { // 如果找到匹配的数据，设置显示文本
          data.value = dataList[0][selectProps.value.label]
        }else{
          data.value = null
        }
      })
    }, // 当modelValue值触发后，同步修改data.value的值
    {immediate: true} // 立即触发一次，给data赋值初始值// 组件创建时立即执行一次
)
//获取表单校验上下文
const {ui} = useUi()
const formValidator = ui.formItem.injectFormItemContext();
// 当data需要变化时，上报给父组件
// 父组件监听到update:modelValue事件后，会更新props.modelValue的值
// 然后watch会被触发，修改data.value的值。
function onDataChange(value) {
  emit('update:modelValue', value)
  data.value = value // 更新本地数据
  //触发校验 // 触发表单校验
  formValidator.onChange()
  formValidator.onBlur()
}

// 初始化选项数据
if (props.dict.url instanceof Function) {
  request(props.dict.url).then((res) => { // 如果url是函数，执行函数获取数据
    options.value = res.data
  })
} else {// 如果url是字符串，设置配置并请求数据
  selectProps.value.label = props.dict.label
  selectProps.value.value = props.dict.value
  request({
    url: props.dict.url
  }).then((res) => {
    options.value = res.data
  })
}


// onMounted(() => {
//   getData({id: props.modelValue})
// })
// 自定义下拉选择器的样式
</script>
<style scoped lang="scss">
.el-select .el-input__wrapper .el-input__inner::placeholder {
  //color: #a8abb2;
  color: #0d84ff;
}

.el-select-v2 {
  .el-select-v2__wrapper {
    .el-select-v2__placeholder.is-transparent {
      //color: #a8abb2;
      color: #0d84ff;
    }
  }
}


</style>
