import { createApp } from 'vue'
import App from './App.vue'
import router from './router/routes'

import { setupCalendar, Calendar, DatePicker } from 'v-calendar'
import 'v-calendar/style.css'

const app = createApp(App)

// 插件必須寫在 mount() 前
app.use(router)
app.use(setupCalendar, {})

// 註冊全局元件
app.component('VCalendar', Calendar)
app.component('VDatePicker', DatePicker)

// 最後一步才 mount
app.mount('#app')
