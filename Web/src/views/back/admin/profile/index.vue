<!-- profile/index.vue - 用户档案管理页面 -->
<template>
  <!-- 页面主容器，设置外边距 -->
    <div style="margin: 20px">
      < !-- 搜索和新增按钮 -->
        <el-button type="primary" @click="searchData">搜索</el-button>
        <el-button type="primary" @click="openForm(null)">新增数据</el-button>
        <el-table :data="data" style="width: 100%; margin-top: 20px;" stripe border>
          <!-- 数据表格 -->
      <el-table-column prop='username' label='用户名'></el-table-column>
      <el-table-column prop='password' label='密码'></el-table-column>
      <el-table-column prop='name' label='姓名'></el-table-column>
      <el-table-column prop='gender' label='性别'></el-table-column>
          <!-- 头像列，使用自定义模板 -->
      <el-table-column label='头像'>
        <template v-slot='{ row }'>
          <img v-if='row.avatar' :src='row.avatar' alt='头像' style='width:50px; height:50px;' />
        </template>
      </el-table-column>
           <!-- 联系信息列 -->
      <el-table-column prop='phone' label='手机号'></el-table-column>
      <el-table-column prop='email' label='邮箱'></el-table-column>
      <el-table-column prop='role.role_name' label='角色'></el-table-column>
      <el-table-column prop='dept' label='所属部门'></el-table-column>
          <!-- 备注列，使用自定义模板处理长文本 -->
      <el-table-column prop='notes' label='备注'>
        <template #default="scope">
            <div style="max-height: 100px;overflow-y:auto; word-break: break-all;">
                {{scope.row.notes}}
            </div>
        </template></el-table-column>
 <!-- 操作列 -->
        <el-table-column label="操作" fixed="right" width="180">
            <template #default="scope">
                <el-button type="warning" @click="openForm(scope.row)">编辑</el-button>
                <el-button type="danger" @click="deleteData(scope.row.id)">删除</el-button>
            </template>
        </el-table-column>
    </el-table>
        <!-- 分页组件 -->
    <el-pagination
      v-model:current-page="pagination.page"
      v-model:page-size="pagination.page_size"
      layout="total,  prev, pager, next, jumper"
      :total="pagination.count"
      @current-change="handleCurrentChange"
    />
        <!-- 编辑/新增对话框 -->
    <el-dialog v-model="dialogVisible" title="数据表单" width="30%">
        <el-form :model="form" label-width="100px">
          <!-- 表单字段 -->
        <el-form-item label='用户名'>
          <el-input v-model='form.username'></el-input>
        </el-form-item>
        <el-form-item label='密码'>
          <el-input v-model='form.password'></el-input>
        </el-form-item>
        <el-form-item label='姓名'>
          <el-input v-model='form.name'></el-input>
        </el-form-item>
        <el-form-item label='性别'>
          <el-input v-model='form.gender'></el-input>
        </el-form-item>
        <el-form-item label='头像'>
<!-- 头像上传组件 -->
            <el-upload
              class="upload-avatar"
              action=""
              :show-file-list="false"
              :on-change="handleavatarChange"
            >
                <img
                    v-if="form.avatarPreview"
                    :src="form.avatarPreview"
                    class="avatar-preview"
                />
                <el-icon v-else><Plus /></el-icon>
            </el-upload>
        </el-form-item>
        <el-form-item label='手机号'>
          <el-input v-model='form.phone'></el-input>
        </el-form-item>
        <el-form-item label='邮箱'>
          <el-input v-model='form.email'></el-input>
        </el-form-item>
          <!-- 角色选择下拉框 -->
        <el-form-item label='角色'>

          <el-select v-model="form.role_id" placeholder="请选择角色">
            <el-option v-for="(item,index) in Role_Datas" :key="index" :label="item.role_name" :value="item.id"/>
          </el-select>
        </el-form-item>
        <el-form-item label='所属部门'>
          <el-input v-model='form.dept'></el-input>
        </el-form-item>
        <el-form-item label='备注'>
          <el-input type='textarea' v-model='form.notes'></el-input>
        </el-form-item>

         </el-form>
       <!-- 对话框底部按钮 -->
            <template #footer>
                <span class="dialog-footer">
                    <el-button type="warning" @click="dialogVisible = false">取 消</el-button>
                    <el-button type="primary" @click="saveData">确 定</el-button>
                </span>
            </template>
        </el-dialog>
    </div>
</template>
<script setup>
import { ref, onMounted, reactive } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import axios from 'axios'
import Cookies from "js-cookie";
// 导入必要的依赖
// 分页相关数据
const pagination = reactive({
  page: 1, // 当前页码
  page_size: 14,// 每页显示数量
  count: 0, // 总数据量
});
// 响应式数据定义
const userInfo = ref({})// 用户信息
const data = ref([])// 表格数据
const dialogVisible = ref(false)// 对话框显示状态
const API_URL = '/api/profile/'// API接口地址
const form = ref({})// 表单数据
const searchQuery = ref({})// 搜索条件
// 组件挂载时执行
onMounted(() => {
    userInfo.value = JSON.parse(Cookies.get('user'));
    fetchData()
    get_Role_Datas()

})
// 文件名解码函数
const decodeFileName = (filePath) => {
  return decodeURIComponent(filePath.split('/').pop()); // 解码文件名并返回
};
// 文件下载函数
const downloadFile = (filePath) => {
  const url = `${filePath}`;
  window.open(url, '_blank');
};
// 页码改变处理函数
const handleCurrentChange = async (val) => {
  pagination.page = val
  const hasSearchCondition = Object.values(searchQuery.value).some((item) => item.trim() !== '');

  if (hasSearchCondition) {
        await searchData();
        } else {
        await fetchData();
        }
}
// 搜索数据函数
const searchData = async () => {
  try {
    const params =
        {
        page: pagination.page,
        page_size: pagination.page_size,
        };
    const response = await axios.post('/api/search/profile/', searchQuery.value, {params});
    data.value = response.data.results;
    pagination.count = response.data.count; // 假设后端返回了分页总数
    } catch (error) {
    ElMessage.error('搜索失败');
    }
}
// 获取所有档案数据
const Profile_Datas = ref([])
const get_Profile_Datas = async () => {
  const res = await axios.get('/api/profile/',{page: 1, page_size: 999 })
  Profile_Datas.value = res.data.results
}
// 获取角色数据
const Role_Datas = ref([])
const get_Role_Datas = async () => {
  const res = await axios.get('/api/role/',{page: 1, page_size: 999 })
  Role_Datas.value = res.data.results
}

      // 获取表格数据
const fetchData = async () => {
  try {
    const params =
        {
            page: pagination.page,
            page_size: pagination.page_size,
        };
        const response = await axios.get(API_URL, {params})
        data.value = response.data.results
        pagination.count = response.data.count;

        } catch (error) {
        ElMessage.error('数据加载失败')
        }
}

// 保存数据函数
const saveData = async () => {
    try {
    const formData = new FormData();
      for (const key in form.value) {
        formData.append(key, form.value[key]);

        if (key === 'avatar') {
            if (form.value[key] instanceof File) {
                    formData.append(key, form.value[key]);
                    }
            else{
                    formData.delete(key)
                    }
          }
        // 删除预览图片数据
          if (key === 'avatarPreview') {
              formData.delete(key)
          }

      }// 根据是否有ID判断是新增还是更新
    if (form.value.id) {
        await axios.put(`${API_URL}${form.value.id}/ `, formData)
        ElMessage.success('数据更新成功')
    } else {
        await axios.post(API_URL, formData)
        ElMessage.success('数据添加成功')
    }
    dialogVisible.value = false
    fetchData()
    } catch (error) {
        ElMessage.error('数据保存失败')
    }
}
// 删除数据函数
const deleteData = async (id) => {
  ElMessageBox.confirm(
      '此操作将永久删除该记录, 是否继续?',
      '警告',
      {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning',
      }
  ).then(async () => {
    
    try {
        await axios.delete(`${API_URL}${id} / `);
        ElMessage.success('数据删除成功');
        fetchData();
        } catch (error) {
        ElMessage.error('数据删除失败');
        }

}).catch(() => {
ElMessage({
        type: 'info',
    message: '已取消删除',
});
});
}

// 打开表单函数
const openForm = (item) => {
    if (item) {
        form.value =
        {...item,avatarPreview: item.avatar,} } else {
        form.value = {} }
    dialogVisible.value = true
}

const handleavatarChange = (file) => {
  const reader = new FileReader();
  reader.onload = (e) => {
    form.value.avatarPreview =
                e.target.result; // 预览
                };
  reader.readAsDataURL(file.raw);
  form.value.avatar = file.raw; // 存储文件
};

</script>
<style scoped>
/* 你可以在这里添加一些样式 */
</style>
