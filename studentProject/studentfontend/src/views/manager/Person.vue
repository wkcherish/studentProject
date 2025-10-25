<template>
  <div>
    <div class="card" style="width:50%;padding:40px;">
      <el-form :model="data.form" ref="formRef" :rules="rules" label-width="100px" label-position="right" style="padding-right: 40px">
        <!-- 方式1: 点击加号上传头像 -->
        <el-form-item label="">
          <el-upload 
            class="avatar-upload" 
            action="http://localhost:9090/files/upload" 
            :headers="uploadHeaders"
            :show-file-list="false"
            :on-success="handleImgUploadSuccess"
            :on-error="handleUploadError"
            :before-upload="beforeUpload">
            <img v-if="data.form.avatar" :src="data.form.avatar" class="avatar">
            <el-icon v-else class="avatar-upload-icon"><Plus/></el-icon>
          </el-upload>
        </el-form-item>

        <el-form-item :label="user.role==='ADMIN'?'管理员账号':'学生学号'" prop="username">
          <el-input v-model="data.form.username" autocomplete="off" disabled />
        </el-form-item>

        <el-form-item label="密码" prop="password" >
          <el-input show-password v-model="data.form.password" autocomplete="off"/>
        </el-form-item>

        <el-form-item :label="user.role==='ADMIN'?'管理员姓名':'学生姓名'">
          <el-input v-model="data.form.name" autocomplete="off"/>
        </el-form-item>

        <el-form-item label="性别">
          <el-radio-group v-model="data.form.gender">
            <el-radio label="男"></el-radio>
            <el-radio label="女"></el-radio>
          </el-radio-group>
        </el-form-item>

        <el-form-item label="手机号">
          <el-input v-model="data.form.phone" autocomplete="off"/>
        </el-form-item>

        <el-form-item label="出生日期">
          <el-date-picker format="YYYY-MM-DD" value-format="YYYY-MM-DD" v-model="data.form.birthday"></el-date-picker>
        </el-form-item>

        <!-- 方式2: 点击按钮上传照片，显示文件信息 -->
        <el-form-item label="头像">
          <el-upload 
            class="upload-demo"
            action="http://localhost:9090/files/upload"
            :headers="uploadHeaders"
            :on-success="handleFileUploadSuccess"
            :on-error="handleUploadError"
            :on-change="handleFileChange"
            :file-list="data.fileList"
            :before-upload="beforeUpload"
            list-type="picture">
            <el-button type="primary" plain>点击上传照片</el-button>
            <template #tip>
              <div class="el-upload__tip" style="margin-top: 5px;">
                支持jpg/png格式，文件大小不超过2MB
              </div>
            </template>
          </el-upload>
        </el-form-item>

        <el-form-item style="padding-left: 60%;">
          <el-button type="primary" @click="update">保存</el-button>
        </el-form-item>
      </el-form>
    </div>
  </div>
</template>

<script setup>
import {reactive,ref,computed} from 'vue'
import {Plus} from '@element-plus/icons-vue'
import request from "@/utils/request"
import {ElMessage} from 'element-plus'
import router from "@/router"

const user = JSON.parse(localStorage.getItem('student-user') || '{}')

// 获取上传headers
const uploadHeaders = computed(() => {
  return {
    'Authorization': `Bearer ${user.token}`
  }
})

// 初始化表单的数据
const data=reactive({
  form:JSON.parse(localStorage.getItem('student-user') || '{}'),
  fileList: []
})

if(data.form){
  data.form.password=''
}

// 添加验证规则
const rules=reactive({
  username:[
    {required:true,message:'请输入账号',trigger:'blur'},
  ],password:[
    {required:true,message:'修改个人资料必须重新输入密码',trigger:'blur'},
  ]
})

const update=()=> {
  // 根据用户角色选择不同的API
  const url = user.role === 'ADMIN' ? '/admin/update' : '/student/update'
  
  // 只发送需要的字段，排除token等
  const updateData = {
    id: data.form.id,
    username: data.form.username,
    password: data.form.password,
    name: data.form.name,
    gender: data.form.gender,
    phone: data.form.phone,
    birthday: data.form.birthday,
    avatar: data.form.avatar
  }
  
  console.log('发送更新数据:', updateData)
  
  request.put(url, updateData).then(res => {
    if (res.code === '200') {
      ElMessage.success('操作成功')
      // 更新localStorage，保留token和role
      const updatedUser = {
        ...data.form,
        token: user.token,
        role: user.role
      }
      localStorage.setItem('student-user', JSON.stringify(updatedUser))
      // 刷新页面以更新头像显示
      setTimeout(() => {
        window.location.reload()
      }, 500)
    } else {
      ElMessage.error(res.msg)
    }
  }).catch(err => {
    console.error('更新失败:', err)
    if(!err.handled){
      ElMessage.error(err.response?.data?.msg || err.message)
    }
  })
}

// 方式1: 点击加号上传头像
const handleImgUploadSuccess=(res)=>{
  console.log('上传成功返回:', res)
  if(res.code === '200' && res.data && res.data.url) {
    data.form.avatar = res.data.url
    ElMessage.success('头像上传成功')
  } else {
    ElMessage.error('头像上传失败')
  }
}

// 方式2: 点击按钮上传照片
const handleFileUploadSuccess=(res, file)=>{
  console.log('文件上传成功返回:', res)
  if(res.code === '200' && res.data && res.data.url) {
    data.form.avatar = res.data.url
    ElMessage.success('照片上传成功')
  } else {
    ElMessage.error('照片上传失败')
  }
}

const handleFileChange=(file, fileList)=>{
  data.fileList = fileList
}

// 上传前的验证
const beforeUpload=(file)=>{
  const isImage = file.type.startsWith('image/')
  const isLt2M = file.size / 1024 / 1024 < 2

  if (!isImage) {
    ElMessage.error('只能上传图片文件!')
    return false
  }
  if (!isLt2M) {
    ElMessage.error('图片大小不能超过 2MB!')
    return false
  }
  return true
}

// 上传错误处理
const handleUploadError=(err)=>{
  console.error('上传失败:', err)
  ElMessage.error('上传失败，请重试')
}
</script>

<style scoped>
.avatar-upload .el-upload{
  border:1px dashed #d9d9d9;
  border-radius: 6px;
  cursor: pointer;
  position: relative;
  overflow: hidden;
}
.avatar-upload .el-upload:hover{
  border-color: #409eff;
}
.el-icon.avatar-upload-icon {
  font-size: 28px;
  color: #8c939d;
  width: 100px;
  height: 100px;
  line-height: 100px;
  text-align: center;
}
.avatar {
  width:100px;
  height: 100px;
  display: block;
}
</style>