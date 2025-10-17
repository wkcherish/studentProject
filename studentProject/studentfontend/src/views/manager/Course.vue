<template>
  <div>
    <div class="card" style="margin-bottom: 10px">
      <el-input style="width: 260px" v-model="data.name" placeholder="请输入要查询的课程名称" :prefix-icon="Search"/>
      <el-button type="primary" style="margin: 0 0 0 10px" plain>查询</el-button>
      <el-button type="info" plain>重置</el-button>
    </div>

    <div class="card" style="margin-bottom: 10px">
      <div>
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
      <el-pagination background layout="prev, pager, next" :total="1000"/>
    </div>
  </div>
</template>

<script setup>
import {reactive} from "vue";
import {Search} from "@element-plus/icons-vue";

const data = reactive({
  name: '',
  tableData: [
    {id: 1, name: '大学英语', number: '001', description: '大学英语不想学-6学分', periods: '36课时', teacher: '张三'},
    {id: 2, name: '高等数学', number: '002', description: '高等数学好难学-4学分', periods: '24课时', teacher: '李四'},
    {id: 3, name: '必修物理', number: '003', description: '必修物理有难度-2学分', periods: '24课时', teacher: '王五'},
    {id: 4, name: '思想政治', number: '004', description: '思想政治必修课-4学分', periods: '18课时', teacher: '赵六'},
    {id: 5, name: '微机原理', number: '005', description: '微机原理很基础-3学分', periods: '24课时', teacher: '钱七'},
    {id: 6, name: '通信原理', number: '006', description: '通信原理很难懂-4学分', periods: '24课时', teacher: '孙八'},
    {id: 7, name: '离散数学', number: '007', description: '离散数学很离散-2学分', periods: '18课时', teacher: '周九'},
    {id: 8, name: '工程制图', number: '008', description: '工程制图好有趣-3学分', periods: '24课时', teacher: '吴十'},
  ],
})

</script>