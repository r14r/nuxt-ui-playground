import './assets/main.css'
import { createApp } from 'vue'
import { createPinia } from 'pinia'
import { createRouter, createWebHistory } from 'vue-router'
import ui from '@nuxt/ui/vue-plugin'
import App from './App.vue'
import Placeholder from './compat/Placeholder.vue'
import Logo from './compat/Logo.vue'
import ProsePre from './compat/ProsePre.vue'
import HomePage from './pages/HomePage.vue'
import ComponentPage from './pages/ComponentPage.vue'
import ComposablePage from './pages/ComposablePage.vue'
import DemoAppPage from './pages/DemoAppPage.vue'
import AIServicesDashboardPage from './pages/AIServicesDashboardPage.vue'
import AIProvidersAdminPage from './pages/AIProvidersAdminPage.vue'
import AIModelsAdminPage from './pages/AIModelsAdminPage.vue'
import AIChatPage from './pages/AIChatPage.vue'
import MailClientPage from './pages/MailClientPage.vue'
import RAGAssistantPage from './pages/RAGAssistantPage.vue'
import AIWorkbenchPage from './pages/AIWorkbenchPage.vue'
import AIPlaygroundPage from './pages/AIPlaygroundPage.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', component: HomePage },
    { path: '/components/:slug', component: ComponentPage },
    { path: '/composables/:slug', component: ComposablePage },
    { path: '/apps/ai-assistant', component: AIChatPage },
    { path: '/apps/mail-client', component: MailClientPage },
    { path: '/apps/rag-assistant', component: RAGAssistantPage },
    { path: '/apps/ai-research-studio', component: AIWorkbenchPage },
    { path: '/apps/document-intelligence', component: AIWorkbenchPage },
    { path: '/apps/ai-data-analyst', component: AIWorkbenchPage },
    { path: '/apps/agent-workflow-studio', component: AIWorkbenchPage },
    { path: '/apps/:slug', component: DemoAppPage },
    { path: '/ai/dashboard', component: AIServicesDashboardPage },
    { path: '/ai/providers', component: AIProvidersAdminPage },
    { path: '/ai/models', component: AIModelsAdminPage },
    { path: '/ai/admin', redirect: '/ai/providers' },
    { path: '/ai/admin/providers', redirect: '/ai/providers' },
    { path: '/ai/admin/models', redirect: '/ai/models' },
    { path: '/ai/playground', component: AIPlaygroundPage },
  ],
})

createApp(App)
  .use(createPinia())
  .use(router)
  .use(ui)
  .component('Placeholder', Placeholder)
  .component('Logo', Logo)
  .component('ProsePre', ProsePre)
  .mount('#app')
