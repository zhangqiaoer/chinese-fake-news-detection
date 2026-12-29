
<template>
<div class="huanying">
<!-- <img src=""> -->
<div class="huanying-text"> 
<h1>欢迎使用</h1>
<h2>基于深度学习的虚假新闻检测系统</h2>
</div>
</div>
</template>
<style scoped lang="scss">
/* 欢迎页面样式 */
.huanying{
  /* 设置背景图片 */
background: url('./bg.jpg') no-repeat;
background-size: cover;
height: 100%;
    /* 欢迎文本样式 */
.huanying-text{
        color: #FFFFff; /* 白色文字 */
position: relative;
top: 48%;/* 垂直居中 */
transform: translateY(-50%);
padding-left: 10%;
letter-spacing: 6px; /* 字间距 */
  /* 标题样式 */
h1{
font-size: 56px;

}
h2{
font-size: 50px;
}
}
}

</style>