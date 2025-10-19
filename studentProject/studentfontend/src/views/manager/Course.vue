<template>
  <div>
    <div class="card" style="margin-bottom: 10px">
      <el-input  style="width: 260px" v-model="data.name" placeholder="请输入要查询的课程名称" :prefix-icon="Search"/>
      <el-input style=" margin-left:10px;width: 260px" v-model="data.number" placeholder="请输入课程编码" :prefix-icon="Search"/>
      <el-input  style="margin-left:10px;width: 260px" v-model="data.teacher" placeholder="请输入任课老师" :prefix-icon="Search"/>
      <el-button type="primary" style="margin: 0 0 0 10px" plain @click="load">查询</el-button>
      <el-button type="info" plain @click="reset" style="margin-left:10px">重置</el-button>
    </div>

    <div class="card" style="margin-bottom: 10px">
      <div>
<!--plain这个作用的就是实现透明标签在鼠标经过的时候有颜色-->
        <el-button type="primary" style="margin-bottom: 5px" plain>新增</el-button>
      </div>
      <div>
        <el-table :data="data.tableData" stripe style="width: 100%">
          <el-table-column prop="id" label="ID" width="80"/>
          <el-table-column prop="name" label="课程名称" width="180"/>
          <el-table-column prop="number" label="课程编号" width="180"/>
          <el-table-column prop="description" label="课程描述" width="240"/>
          <el-table-column prop="periods" label="课时" width="180"/>
          <el-table-column prop="teacher" label="任课教师"/>
          <el-table-column label="操作" align="center">
            <template #default="scope">
              <el-button type="primary" size="small" plain>编辑</el-button>
              <el-button type="danger" size="small" plain>删除</el-button>
            </template>
          </el-table-column>
        </el-table>
      </div>
    </div>

    <div class="card">
      <el-pagination v-model:current-page="data.pageNum" v-model:page-size="data.pageSize"
                     @current-change="handleCurrentChange" background layout="prev, pager, next" :total="data.total"/>
    </div>
  </div>
</template>

<script setup>
import {reactive} from "vue"
import {Search} from "@element-plus/icons-vue"
import request from "@/utils/request"

const data = reactive({
  name: '',
  number :'',
  teacher:'',
  tableData: [],
  total:0,
  pageNum: 1,
  pageSize:5
})

// 进行请求加载
const load=()=>{
  request.get('/course/selectPage',{
    params:{
      pageNum:data.pageNum,
      pageSize:data.pageSize,
      name:data.name,
      number:data.number,
      teacher:data.teacher,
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
  data.name = ''
  data.number=''
  data.teacher=''
  load()
}
</script>