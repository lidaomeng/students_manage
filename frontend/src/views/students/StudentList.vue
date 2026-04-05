<template>
  <div class="student-list">
    <!-- 页头 -->
    <div class="page-header">
      <h2>学生信息管理</h2>
      <el-button type="primary" :icon="Plus" @click="openCreate">新增学生</el-button>
    </div>

    <!-- 搜索栏 -->
    <el-card class="search-card" shadow="never">
      <el-form :model="query" inline @submit.prevent="handleSearch">
        <el-form-item label="姓名">
          <el-input v-model="query.name" placeholder="姓名" clearable style="width:140px" />
        </el-form-item>
        <el-form-item label="学号">
          <el-input v-model="query.student_no" placeholder="学号" clearable style="width:140px" />
        </el-form-item>
        <el-form-item label="专业">
          <el-input v-model="query.major" placeholder="专业" clearable style="width:140px" />
        </el-form-item>
        <el-form-item label="年级">
          <el-input v-model="query.grade" placeholder="年级" clearable style="width:120px" />
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="query.status" placeholder="全部" clearable style="width:110px">
            <el-option label="在读" value="active" />
            <el-option label="已毕业" value="graduated" />
            <el-option label="休学" value="suspended" />
            <el-option label="退学" value="withdrawn" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" :icon="Search" native-type="submit" @click="handleSearch">搜索</el-button>
          <el-button :icon="Refresh" @click="handleReset">重置</el-button>
        </el-form-item>
      </el-form>
    </el-card>

    <!-- 表格 -->
    <el-card shadow="never" class="table-card">
      <el-table
        v-loading="loading"
        :data="students"
        stripe
        border
        row-key="id"
        style="width: 100%"
      >
        <el-table-column prop="student_no" label="学号" width="120" fixed />
        <el-table-column prop="name" label="姓名" width="100" fixed />
        <el-table-column label="性别" width="70" align="center">
          <template #default="{ row }">
            <el-tag v-if="row.gender" size="small" :type="row.gender === 'male' ? 'primary' : row.gender === 'female' ? 'danger' : 'info'">
              {{ GENDER_MAP[row.gender as Gender] }}
            </el-tag>
            <span v-else>-</span>
          </template>
        </el-table-column>
        <el-table-column prop="major" label="专业" min-width="120" show-overflow-tooltip />
        <el-table-column prop="class_name" label="班级" min-width="120" show-overflow-tooltip />
        <el-table-column prop="grade" label="年级" width="90" />
        <el-table-column prop="phone" label="手机号" width="130" />
        <el-table-column prop="email" label="邮箱" min-width="160" show-overflow-tooltip />
        <el-table-column prop="enrollment_date" label="入学日期" width="115" />
        <el-table-column label="状态" width="90" align="center">
          <template #default="{ row }">
            <el-tag :type="STATUS_TYPE[row.status as StudentStatus]" size="small">
              {{ STATUS_MAP[row.status as StudentStatus] }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="150" fixed="right" align="center">
          <template #default="{ row }">
            <el-button link type="primary" :icon="Edit" @click="openEdit(row)">编辑</el-button>
            <el-button link type="danger" :icon="Delete" @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>

      <!-- 分页 -->
      <div class="pagination-wrap">
        <el-pagination
          v-model:current-page="query.page"
          v-model:page-size="query.page_size"
          :total="total"
          :page-sizes="[10, 20, 50, 100]"
          layout="total, sizes, prev, pager, next, jumper"
          @change="fetchList"
        />
      </div>
    </el-card>

    <!-- 新增/编辑 Dialog -->
    <el-dialog
      v-model="dialogVisible"
      :title="isEdit ? '编辑学生' : '新增学生'"
      width="680px"
      :close-on-click-modal="false"
      destroy-on-close
    >
      <el-form
        ref="formRef"
        :model="formData"
        :rules="formRules"
        label-width="90px"
        label-position="right"
      >
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="学号" prop="student_no">
              <el-input v-model="formData.student_no" placeholder="请输入学号" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="姓名" prop="name">
              <el-input v-model="formData.name" placeholder="请输入姓名" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="性别" prop="gender">
              <el-select v-model="formData.gender" placeholder="请选择" clearable style="width:100%">
                <el-option label="男" value="male" />
                <el-option label="女" value="female" />
                <el-option label="其他" value="other" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="出生日期" prop="birth_date">
              <el-date-picker
                v-model="formData.birth_date"
                type="date"
                placeholder="选择日期"
                value-format="YYYY-MM-DD"
                style="width:100%"
              />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="手机号" prop="phone">
              <el-input v-model="formData.phone" placeholder="11位手机号" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="邮箱" prop="email">
              <el-input v-model="formData.email" placeholder="请输入邮箱" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="专业" prop="major">
              <el-input v-model="formData.major" placeholder="请输入专业" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="班级" prop="class_name">
              <el-input v-model="formData.class_name" placeholder="请输入班级" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="年级" prop="grade">
              <el-input v-model="formData.grade" placeholder="如：2024级" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="入学日期" prop="enrollment_date">
              <el-date-picker
                v-model="formData.enrollment_date"
                type="date"
                placeholder="选择日期"
                value-format="YYYY-MM-DD"
                style="width:100%"
              />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="状态" prop="status">
              <el-select v-model="formData.status" style="width:100%">
                <el-option label="在读" value="active" />
                <el-option label="已毕业" value="graduated" />
                <el-option label="休学" value="suspended" />
                <el-option label="退学" value="withdrawn" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="24">
            <el-form-item label="家庭地址" prop="address">
              <el-input v-model="formData.address" type="textarea" :rows="2" placeholder="请输入地址" />
            </el-form-item>
          </el-col>
        </el-row>
      </el-form>

      <template #footer>
        <el-button @click="dialogVisible = false">取 消</el-button>
        <el-button type="primary" :loading="submitLoading" @click="handleSubmit">
          确 定
        </el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox, type FormInstance, type FormRules } from 'element-plus'
import { Plus, Search, Refresh, Edit, Delete } from '@element-plus/icons-vue'
import { studentApi } from '@/api/student'
import type { Student, StudentCreate, StudentQuery, Gender, StudentStatus } from '@/types'

// ── 常量映射 ─────────────────────────────────────────────────────────────────
const GENDER_MAP: Record<Gender, string> = { male: '男', female: '女', other: '其他' }
const STATUS_MAP: Record<StudentStatus, string> = {
  active: '在读',
  graduated: '已毕业',
  suspended: '休学',
  withdrawn: '退学'
}
const STATUS_TYPE: Record<StudentStatus, string> = {
  active: 'success',
  graduated: 'info',
  suspended: 'warning',
  withdrawn: 'danger'
}

// ── 列表数据 ─────────────────────────────────────────────────────────────────
const loading = ref(false)
const students = ref<Student[]>([])
const total = ref(0)

const query = reactive<StudentQuery>({
  page: 1,
  page_size: 10,
  name: '',
  student_no: '',
  major: '',
  grade: '',
  status: ''
})

async function fetchList() {
  loading.value = true
  try {
    // 过滤空字符串参数
    const params: StudentQuery = Object.fromEntries(
      Object.entries(query).filter(([, v]) => v !== '' && v !== null && v !== undefined)
    ) as StudentQuery
    const { data } = await studentApi.list(params)
    students.value = data.items
    total.value = data.total
  } finally {
    loading.value = false
  }
}

function handleSearch() {
  query.page = 1
  fetchList()
}

function handleReset() {
  query.name = ''
  query.student_no = ''
  query.major = ''
  query.grade = ''
  query.status = ''
  query.page = 1
  fetchList()
}

// ── 表单 Dialog ──────────────────────────────────────────────────────────────
const dialogVisible = ref(false)
const isEdit = ref(false)
const editId = ref<number | null>(null)
const submitLoading = ref(false)
const formRef = ref<FormInstance>()

const defaultForm = (): StudentCreate => ({
  student_no: '',
  name: '',
  gender: null,
  birth_date: null,
  phone: null,
  email: null,
  address: null,
  class_name: null,
  major: null,
  grade: null,
  enrollment_date: null,
  status: 'active'
})

const formData = reactive<StudentCreate>(defaultForm())

const formRules: FormRules = {
  student_no: [{ required: true, message: '学号不能为空', trigger: 'blur' }],
  name: [{ required: true, message: '姓名不能为空', trigger: 'blur' }],
  phone: [{ pattern: /^\d{11}$/, message: '手机号须为11位数字', trigger: 'blur' }],
  email: [{ type: 'email', message: '邮箱格式不正确', trigger: 'blur' }],
  status: [{ required: true, message: '请选择状态', trigger: 'change' }]
}

function openCreate() {
  isEdit.value = false
  editId.value = null
  Object.assign(formData, defaultForm())
  dialogVisible.value = true
}

function openEdit(row: Student) {
  isEdit.value = true
  editId.value = row.id
  Object.assign(formData, {
    student_no: row.student_no,
    name: row.name,
    gender: row.gender,
    birth_date: row.birth_date,
    phone: row.phone,
    email: row.email,
    address: row.address,
    class_name: row.class_name,
    major: row.major,
    grade: row.grade,
    enrollment_date: row.enrollment_date,
    status: row.status
  })
  dialogVisible.value = true
}

async function handleSubmit() {
  if (!formRef.value) return
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return

  // 将空字符串字段转换为 null 再提交
  const payload: Record<string, unknown> = Object.fromEntries(
    Object.entries(formData).map(([k, v]) => [k, v === '' ? null : v])
  )

  submitLoading.value = true
  try {
    if (isEdit.value && editId.value !== null) {
      await studentApi.update(editId.value, payload)
      ElMessage.success('更新成功')
    } else {
      await studentApi.create(payload as StudentCreate)
      ElMessage.success('新增成功')
    }
    dialogVisible.value = false
    fetchList()
  } finally {
    submitLoading.value = false
  }
}

// ── 删除 ─────────────────────────────────────────────────────────────────────
async function handleDelete(row: Student) {
  await ElMessageBox.confirm(
    `确定要删除学生【${row.name}（${row.student_no}）】吗？`,
    '警告',
    { confirmButtonText: '确定删除', cancelButtonText: '取消', type: 'warning' }
  ).catch(() => null)

  await studentApi.remove(row.id)
  ElMessage.success('删除成功')
  // 若当前页删完则退回上一页
  if (students.value.length === 1 && (query.page ?? 1) > 1) {
    query.page = (query.page ?? 1) - 1
  }
  fetchList()
}

onMounted(fetchList)
</script>

<style scoped>
.student-list {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.page-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.page-header h2 {
  margin: 0;
  font-size: 20px;
  color: #303133;
}

.search-card :deep(.el-card__body) {
  padding: 16px 20px 0;
}

.table-card :deep(.el-card__body) {
  padding: 16px;
}

.pagination-wrap {
  display: flex;
  justify-content: flex-end;
  margin-top: 16px;
}
</style>
