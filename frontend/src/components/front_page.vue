<template>

<!-- 左側：日曆 -->
<section class="bg-primary bg-opacity-10 d-inline-block align-top" style="width:35%; height: 300px;">
  <div class="p-3">
    <VDatePicker expanded v-model="date" mode="date" @update:modelValue="onDateChange"/>
  </div>
</section>


<!-- 右側：課程新增與刪除 -->
<section class="bg-primary bg-opacity-10 d-inline-block align-top" style="width:65%; height: 300px;">
<div class="container">
    <form class="p-5">
    <div class="row">
        <div class="col-3">
            <div class="mb-3 p-1">
                <label for="courseCode" class="form-label">Course Code</label>
            </div>
            <div class="mb-3 p-1">
                <label for="courseName" class="form-label">Course Name</label>
            </div>
        </div>

        <div class="col-5">
            <div class="mb-3 ">
                <input type="number" v-model="code" class="form-control "  id="courseCode" >
            </div>
            <div class="mb-3">
                <input type="text" v-model="name" class="form-control" id="courseName" onkeypress="if(event.key===' ') event.preventDefault()">
            </div>
        </div>
    </div>
    
    <button type="button" class="btn btn-outline-success me-3" data-bs-toggle="modal" data-bs-target="#Add_Course">Add Course</button>
    <div class="modal" id="Add_Course" tabindex="-1">
        <div class="modal-dialog modal-cen">
            <div class="modal-content">
            <div class="modal-header">
                <h5 class="modal-title">Add Course</h5>
                <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
            </div>
            <div class="modal-body">
                <p>Do you wanna add this course</p>
            </div>
            <div class="modal-footer">
                <button type="button" class="btn btn-outline-secondary" data-bs-dismiss="modal">Close</button>
                <button type="button" @click="addCourse" class="btn btn-outline-success">Save Changes</button>
            </div>
            </div>
        </div>
    </div>

    <button type="button" class="btn btn-outline-danger" data-bs-toggle="modal" data-bs-target="#Del_Course">Del Course</button>
    <div class="modal" id="Del_Course" tabindex="-1">
        <div class="modal-dialog modal-cen">
            <div class="modal-content">
            <div class="modal-header">
                <h5 class="modal-title">Del Course</h5>
                <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
            </div>
            <div class="modal-body">
                <p>Do you wanna del this course</p>
            </div>
            <div class="modal-footer">
                <button type="button" class="btn btn-outline-secondary" data-bs-dismiss="modal">Close</button>
                <button @click="deleteCourse" class="btn btn-outline-danger">Save Changes</button>
            </div>
            </div>
        </div>
    </div>
    
    </form>
</div>
</section>

<!-- 下方課程卡片按鈕區 -->
<section class="bg-secondary bg-opacity-10 py-3 fill-remaining">
  <div class="container">
    <div class="d-flex flex-wrap gap-2">
      <!-- 動態生成按鈕 -->
      <button v-for="c in courses" :key="c.code" class="btn btn-outline-secondary text-center" @click="goToCourse(c)">
        <div><strong>{{ c.code }}</strong></div>
        <div>{{ c.name }}</div>
      </button>
    </div>
  </div>
</section>



</template>

<script setup lang="ts">
import { ref, watch} from 'vue'
import axios from 'axios'

const code = ref("")
const name = ref("")
const courses = ref<{ code: string; name: string }[]>([])
const date = ref(new Date())


// 取得課程列表
async function fetchCourses() {
  const res = await axios.get("/api/courses/list",{params: { date: formatDate(date.value) }})
  courses.value = res.data.courses || []
}

// 新增課程
async function addCourse() {
  await axios.post("/api/courses/create", {date: formatDate(date.value), code: code.value, name: name.value })
  courses.value = [...courses.value, { code: code.value, name: name.value }]
  code.value = ""
  name.value = ""
}

// 刪除課程
async function deleteCourse() {
  await axios.post(`/api/courses/${formatDate(date.value)}/${code.value}/delete`)
  courses.value = courses.value.filter(c => c.code !== code.value) // 前端也移除
  code.value = ""
  name.value = ""
}

// 調整日期格式
function formatDate(d: Date) {
  const y = d.getFullYear()
  const m = String(d.getMonth() + 1).padStart(2, '0')
  const day = String(d.getDate()).padStart(2, '0')
  return `${y}-${m}-${day}` // YYYY-MM-DD
}

// 點擊按鈕跳轉
function goToCourse(course: { code: string; name: string }) {
  window.location.href = `/main_page?course_id=${course.code}&date=${formatDate(date.value)}`

  // window.location.href = "2A.h" // 先暫用 2A.h
}

/* -------- URL 與 date 同步相關函式 -------- */
function readDateFromUrl() {
  const params = new URLSearchParams(window.location.search)
  const d = params.get('date')
  if (!d) return null
  const parts = d.split('-')
  if (parts.length !== 3) return null
  const y = Number(parts[0]), m = Number(parts[1]) - 1, day = Number(parts[2])
  const dt = new Date(y, m, day)
  return isNaN(dt.getTime()) ? null : dt
}

function pushDateToUrl(d: Date) {
  const s = formatDate(d)
  const url = new URL(window.location.href)
  url.searchParams.set('date', s)
  window.history.replaceState({}, '', url.toString())
}

// 當日期改變（綁定到 VDatePicker 的 update:modelValue）
function onDateChange(newDate?: Date) {
  // date.value 已由 VDatePicker 更新
  pushDateToUrl(date.value) // URL 同步
  fetchCourses()            // 抓取該日期課程
}

/* -------- 監聽與初始化 -------- */

// 也保留 watch（如果你習慣用 watch），但 onDateChange 已經直接呼叫 fetch
watch(date, function () {
  // 可選：同步 URL（避免只有 watch 發生時不同步）
  pushDateToUrl(date.value)
})

// 一開始從 URL 讀 date（若有）再抓資料
const initial = readDateFromUrl()
if (initial) date.value = initial

fetchCourses()
</script>

<style scoped></style>
