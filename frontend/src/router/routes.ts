import { createRouter, createWebHistory } from 'vue-router'
import FrontPage from '../components/front_page.vue'
import MainPage from '../components/main_page.vue'

const routes = [
  // { path: '/', component: FrontPage },
  { path: '/', component: MainPage }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
