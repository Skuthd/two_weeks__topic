<template>
    <nav class="navbar navbar-dark bg-primary mb-4">
      <div class="container-fluid">
        <span class="navbar-brand mb-0 h1">點名系統｜出席紀錄</span>
      </div>
    </nav>

    <div class="container">
      <div class="row">
        <!-- 左邊：攝影機 -->
        <div class="col-md-6 mb-4">
          <h5 class="mb-3">即時攝影機影像</h5>
          <img :src="`/video_feed?course_id=${courseId}`" id="camera-stream" />
          <div class="mt-5 d-flex gap-3">
            <button class="btn btn-outline-danger" style="height: 50px; width: 300px;" @click="runRecognition">啟動人臉辨識簽到系統</button>
            <button class="btn btn-outline-secondary" style="width: 50px; width: 300px;" @click="stopCapture">停止拍照</button>
          </div>

          <hr>
          <h5>新增學生</h5>
          <div class="mb-2">
            <input v-model="newstudent_id" class="form-control mb-2" placeholder="學號" />
            <input v-model="newName" class="form-control mb-2" placeholder="姓名" />
            <button class="btn btn-outline-success w-100" @click="addStudent">新增學生</button>
          </div>
          
        </div>

        <!-- 右邊：出席名單 -->
        <div class="col-md-6">
          <div class="d-flex justify-content-between align-items-center mb-2">
            <h5>課程出席紀錄</h5>
          </div>
          <p class="text-muted">課程代碼：{{ courseId }} | 點名日期：2025-06-12</p>

          <div id="stats-box" class="alert alert-info py-2 mb-3">
            出席統計：{{ statsText }}
          </div>

          <div style="max-height: 70vh; overflow-y: auto;">
            <table class="table table-bordered table-hover">
              <thead class="table-light">
                <tr>
                  <th>學號</th>
                  <th>姓名</th>
                  <th>出席狀態</th>
                  <th>操作</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="student in students" :key="student.student_id">
                  <td>{{ student.student_id }}</td>
                  <td>{{ student.name }}</td>
                  <td :class="statusClass[student.status]">{{ statusText[student.status] }}</td>
                  <td>
                    <div class="d-flex gap-1">
                      <button
                        class="btn btn-sm"
                        :class="student.status==='absent'?'btn-outline-success':'btn-outline-warning'"
                        @click="toggleStatus(student)"
                      >
                        {{ student.status==='absent'?'補點名':'取消點名' }}
                      </button>
                      <button class="btn btn-sm btn-outline-danger" @click="deleteStudent(student)">刪除</button>
                    </div>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from 'axios'

const courseId = new URLSearchParams(window.location.search).get('course_id') || ''
const students = ref<{student_id:string,name:string,status:'present'|'absent'}[]>([])
const newstudent_id = ref('')
const newName = ref('')
const statsText = ref('載入中...')
const statusText = { present: '已到', absent: '未到' }
const statusClass = { present: 'status-present', absent: 'status-absent' }

const date = new URLSearchParams(window.location.search).get('date') || ''


// =================== 功能函式 ===================
async function fetchAndUpdate(){
  const res = await axios.get('/api/students/list', {
  params: { course_id: courseId, date: date }
})
  students.value = res.data.students || []
  updateStats()
}

async function toggleStatus(student: any) {
  const res = await axios.post(`/api/students/${student.student_id}/toggle`)
  if(res.data.success){
    student.status = res.data.new_status
    updateStats()
  } else {
    alert('更新失敗')
  }
}

async function deleteStudent(student:any){
  if(confirm(`確認刪除學生 ${student.student_id}?`)){
    const res = await axios.post(`/api/students/${student.student_id}/delete`)
    if(res.data.success) fetchAndUpdate()
    else alert(res.data.error)
  }
}

async function addStudent(){
  if(!newstudent_id.value || !newName.value) return alert('學號或姓名不可為空')
  const res = await axios.post('/api/students/create',{
    student_id:newstudent_id.value,
    name:newName.value
  })
  if(res.data.success){
    newstudent_id.value = ''
    newName.value = ''
    fetchAndUpdate()
  } else alert(res.data.error)
}

async function updateStats(){
  const presentCount = students.value.filter(s=>s.status==='present').length
  statsText.value = `已到 ${presentCount} / ${students.value.length}`
}

// =================== 拍照控制 ===================
async function runRecognition(){
  const res = await axios.post(`/run_capture?course_id=${courseId}`)
  alert(res.data.success?'✅ 人臉辨識系統已啟動及自動拍照偵測已啟動':'❌ '+res.data.error)
}

async function stopCapture(){
  const res = await axios.post('/stop_capture')
  if(res.data.success) alert('🛑 拍照已停止')
  else alert('❌ 無法停止拍照：'+res.data.error)
}

// =================== 初始化 ===================
onMounted(()=>{
  fetchAndUpdate()
  setInterval(fetchAndUpdate,5000)
})
</script>

<style scoped>
.status-present { color: rgb(115, 222, 115); font-weight: bold; }
.status-absent { color: rgb(232, 94, 94); font-weight: bold; }
#camera-stream { width: 100%; height: auto; border: 2px solid #007bff; }
.btn-action { width: 100%; }
#stats-box { font-size: 1rem; font-weight: bold; }
</style>
