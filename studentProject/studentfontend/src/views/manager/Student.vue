<template>
  <div>
    <div class="card" style="margin-bottom: 10px">
      <el-input  style="width: 260px" v-model="data.username" placeholder="请输入要查询学生学号"
                 :prefix-icon="Search"/>
      <el-input  style="margin-left: 10px; width: 260px" v-model="data.name" placeholder="请输入要查询学生姓名"
                 :prefix-icon="Search"/>
      <el-button type="primary" style="margin: 0 0 0 10px" plain @click="load">查询</el-button>
      <el-button type="info" plain @click="reset" style="margin-left:10px">重置</el-button>
    </div>

    <div class="card" style="margin-bottom: 10px">
      <div>
        <!--plain这个作用的就是实现透明标签在鼠标经过的时候有颜色-->
        <el-button type="primary" style="margin-bottom: 5px" @click="handleAdd" plain>新增</el-button>
      </div>
      <div>
        <el-table :data="data.tableData" stripe style="width: 100%">
          <el-table-column prop="id" label="ID" width="80" align="center"/>
          <el-table-column prop="username" label="学生学号" align="center"/>
          <el-table-column prop="name" label="学生姓名" align="center"/>
          <el-table-column prop="gender" label="性别" align="center"/>
          <el-table-column prop="phone" label="手机号" align="center"/>
          <el-table-column prop="birthday" label="出生日期" align="center"/>
          <el-table-column prop="avatar" label="头像" align="center">
<!--            按行显示-->
<!--            :preview-src-list="[scope.row.avatar]"实现预览-->
<!--            :preview-teleported="true"这个参数保证点击图片时，可以正常实现放大功能，图上是在界面上方的，而不会与界面中的其他内容发生嵌套-->
            <template #default="scope">
              <el-image v-if="scope.row.avatar" :src="scope.row.avatar" :preview-src-list="[scope.row.avatar]"
              :preview-teleported="true" style="width:40px;height:40px;"></el-image>
            </template>
          </el-table-column>
          <el-table-column label="操作" align="center">
            <template #default="scope">
<!--          通过scope.row实现拿取一行的内容-->
              <el-button type="primary" size="small" plain @click="handleEdit(scope.row)">编辑</el-button>
              <el-button type="danger" size="small" plain @click="handleDelete(scope.row.id)">删除</el-button>
            </template>
          </el-table-column>
        </el-table>
      </div>
    </div>

<!--    分页控件-->
    <div class="card">
      <el-pagination v-model:current-page="data.pageNum" v-model:page-size="data.pageSize"
                     @current-change="handleCurrentChange" background layout="prev, pager, next" :total="data.total"/>
    </div>
  </div>
  <el-dialog width="35%" v-model="data.formVisible" title="学生信息">
<!--    新增时制定一些规则   通过:rules来实现-->
    <el-form :model="data.form" :rules="rules" ref="formRef" label-width="100px" label-position="right" style="padding-right: 45px">
      <el-form-item label="学生学号" prop="username">
        <el-input v-model="data.form.username" autocomplete="off" />
      </el-form-item>
      <el-form-item label="密码">
        <el-input v-model="data.form.password" autocomplete="off" />
      </el-form-item>
      <el-form-item label="学生姓名">
        <el-input v-model="data.form.name" autocomplete="off" />
      </el-form-item>
<!--      对性别进行封装-->
      <el-form-item label="性别">
        <el-radio-group v-model="data.form.gender">
          <el-radio label="男"></el-radio>
          <el-radio label="女"></el-radio>
        </el-radio-group>
      </el-form-item>
      <el-form-item label="手机号">
        <el-input v-model="data.form.phone" autocomplete="off" />
      </el-form-item>
<!--    出生日期-->
      <el-form-item label="出生日期">
        <el-date-picker format="YYYY-MM-DD" value-format="YYYY-MM-DD" v-model="data.form.birthday"></el-date-picker>
      </el-form-item>
      <el-form-item label="头像">
<!--        成功之后执行一下handleImgUploadSuccess这个函数-->
       <el-upload action="http://localhost:9090/files/upload" list-type="picture"
       :on-success="handleImgUploadSuccess">
<!--         内部封装一个按钮-->
         <el-button type="primary">
           上传头像
         </el-button>
       </el-upload>
      </el-form-item>
    </el-form>
    <template #footer>
      <span class="dialog-footer">
        <el-button @click="data.formVisible=false" plain>取消</el-button>
        <el-button type="primary" @click="save" plain>
          保存
        </el-button>
      </span>
    </template>
  </el-dialog>
</template>

<script setup>
import {reactive,ref} from "vue"
import {Search} from "@element-plus/icons-vue"
import request from "@/utils/request"
import {ElMessage, ElMessageBox} from "element-plus"

// reactive()是vue的一个响应式函数
const data = reactive({
  username: '',
  name :'',
  tableData: [],
  total:0,
  pageNum: 1,
  pageSize:5,
  formVisible: false,
  // 添加默认值,初始化学生的登录密码,后边学生自己修改密码就可以
  form:{password:'123456'},
})

// 进行请求加载
const load=()=>{
  request.get('/student/selectPage',{
    params:{
      pageNum:data.pageNum,
      pageSize:data.pageSize,
      username:data.username,
      name:data.name,
    }
  }).then(res=>{
    data.tableData = res.data?.list || []
    data.total = res.data?.total || 0
  })
}

//加载一次,获取课程数据
load()

// 按键一案就行改变页码界面
const handleCurrentChange = ()=>{
  // 翻页的时候重新加载数据
  load()
}
const reset = ()=>{
  data.username = ''
  data.name = ''
  load()
}

const rules=reactive({
  username:[
    {required:true,message:'请输入学生学号',trigger:'blur'}],
  password:[
    {required:true,message:'请输入密码',trigger:'blur'}]
})

const formRef = ref()

// 点击新增,弹出对话框
const handleAdd=()=>{
  data.formVisible = true
  data.form={
    password:'123456'
  }
}
// 实现表单的保存
const save = ()=>{
  formRef.value.validate((valid)=>{
    if(valid){
      request.request({
        // url:data.form.id?编辑:新增
        url:data.form.id?'/student/update':'/student/add',
        method:data.form.id?'put':'post',
        data:data.form
      }).then(res=>{
        if(res.code==='200'){
          ElMessage.success('操作成功')
          data.formVisible = false
          load()
        }else {
          ElMessage.error(res.msg)
        }
      }).catch(err=>{
        if(err.response?.data?.code==='401') {
          localStorage.removeItem('student-user')
        }
        ElMessage.error(err.response?.data?.msg || err.message)
      })
    }
  })
}

// 实现编辑功能
const handleEdit=(row)=>{
  data.form=JSON.parse(JSON.stringify(row))
  data.formVisible=true
  data.form.password='123456'
}

// 实现删除功能
const handleDelete = (id) => {
  ElMessageBox.confirm('删除后内容将无法恢复，您确认删除嘛？', '删除确认', {type: 'warning'}).then(res => {
    request.delete('/student/delete/' + id).then(res => {
      if (res.code === '200') {
        ElMessage.success('删除成功')
        load()
      } else {
        ElMessage.error(res.msg)
      }
    }).catch(err => {
      if(err.response?.data?.code==='401') {
        localStorage.removeItem('student-user')
      }
      ElMessage.error(err.response?.data?.msg || err.message)
    })
  }).catch(() => {
    // 用户点击取消，不做任何处理
  })
}

const handleImgUploadSuccess = (res)=>{
  data.form.avatar = res.data.url
}

</script>
