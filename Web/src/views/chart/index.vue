
<template>
  <div class="dashboard">
    <!-- 标题 -->
    <h1 class="title">数据可视化大屏</h1>

  </div>
</template>
<script setup>
import { use } from 'echarts/core';// ECharts 核心功能
import { CanvasRenderer } from 'echarts/renderers';// Canvas 渲染器
import { PieChart, BarChart, LineChart } from 'echarts/charts';// 图表类型：饼图、柱状图、折线图
import { TitleComponent, TooltipComponent, LegendComponent, GridComponent } from 'echarts/components';
import VChart from 'vue-echarts'; // Vue ECharts 组件
import { ref, onMounted } from 'vue' // Vue 组合式 API
import axios from 'axios'// HTTP 请求工具

// 注册所需的 ECharts 组件
use([CanvasRenderer, PieChart, BarChart, LineChart, TitleComponent, TooltipComponent, LegendComponent, GridComponent]);
// 组件挂载时的生命周期钩子
onMounted(() => {

})

</script>
<style scoped>
/* 仪表盘容器样式 */
.dashboard{
  height: 100%; /* 占满容器高度 */
  min-height: 100vh; /* 最小高度为视口高度 */
  overflow-y:scroll; /* 垂直滚动 */

}
/* 标题样式 */
.title {
  text-align: center;
  font-size: xx-large;
}
/* 图表容器样式 */
.chart {
  height: 400px;
  background-color: #fff;
  border-radius: 8px;  /* 圆角边框 */
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
}
</style>