<script setup lang="ts">
import { computed, onMounted, reactive, ref, watch } from 'vue'
import { useRoute } from 'vue-router'
import {
  createDemoCustomer,
  createDemoProduct,
  getApp,
  importDemoDocument,
  refreshDemoJobs,
  saveRetrievalSettings,
} from '../api'
import type { DemoAppDetail } from '../types'
import AnimatedLineChart from '../components/AnimatedLineChart.vue'
import AnimatedBarChart from '../components/AnimatedBarChart.vue'

const route = useRoute()
const toast = useToast()
const app = ref<DemoAppDetail | null>(null)
const loading = ref(false)
const error = ref('')
const customerSearch = ref('')
const customerStatus = ref('All')
const productSearch = ref('')
const productCategory = ref('All')
const customerModal = ref(false)
const productModal = ref(false)
const importModal = ref(false)
const saving = ref(false)

const customerForm = reactive({ company: '', contact: '', plan: 'Pro', mrr: '€490', status: 'Trial' })
const productForm = reactive({ name: '', category: 'AI', price: '€990', stock: 10, status: 'Draft' })
const documentForm = reactive({ title: '', type: 'Markdown', chunks: 12 })
const retrieval = reactive({ embedding_model: '', top_k: 8, chunk_size: 768 })

const columns = {
  users: [
    { accessorKey: 'name', header: 'Name' },
    { accessorKey: 'email', header: 'Email' },
    { accessorKey: 'role', header: 'Role' },
    { accessorKey: 'status', header: 'Status' },
  ],
  jobs: [
    { accessorKey: 'name', header: 'Job' },
    { accessorKey: 'type', header: 'Type' },
    { accessorKey: 'status', header: 'Status' },
    { accessorKey: 'progress', header: 'Progress %' },
    { accessorKey: 'updated_at', header: 'Updated' },
  ],
  documents: [
    { accessorKey: 'title', header: 'Document' },
    { accessorKey: 'type', header: 'Type' },
    { accessorKey: 'chunks', header: 'Chunks' },
    { accessorKey: 'status', header: 'Status' },
  ],
  customers: [
    { accessorKey: 'company', header: 'Company' },
    { accessorKey: 'contact', header: 'Contact' },
    { accessorKey: 'plan', header: 'Plan' },
    { accessorKey: 'mrr', header: 'MRR' },
    { accessorKey: 'status', header: 'Status' },
  ],
  products: [
    { accessorKey: 'name', header: 'Product' },
    { accessorKey: 'category', header: 'Category' },
    { accessorKey: 'price', header: 'Price' },
    { accessorKey: 'stock', header: 'Stock' },
    { accessorKey: 'status', header: 'Status' },
  ],
}

async function load() {
  loading.value = true
  error.value = ''
  try {
    app.value = await getApp(String(route.params.slug))
    if (app.value.slug === 'knowledge-base') {
      retrieval.embedding_model = app.value.data.embedding_models?.[0] ?? ''
      retrieval.top_k = app.value.data.settings?.top_k ?? 8
      retrieval.chunk_size = app.value.data.settings?.chunk_size ?? 768
    }
  } catch (e) {
    error.value = e instanceof Error ? e.message : 'Unable to load demo application'
  } finally {
    loading.value = false
  }
}

onMounted(load)
watch(() => route.params.slug, load)

const metrics = computed(() => app.value?.data.metrics ?? [])
const filteredCustomers = computed(() => {
  const rows = app.value?.data.customers ?? []
  const q = customerSearch.value.trim().toLowerCase()
  return rows.filter((row: any) => {
    const textMatch = !q || `${row.company} ${row.contact} ${row.plan}`.toLowerCase().includes(q)
    const statusMatch = customerStatus.value === 'All' || row.status === customerStatus.value
    return textMatch && statusMatch
  })
})
const filteredProducts = computed(() => {
  const rows = app.value?.data.products ?? []
  const q = productSearch.value.trim().toLowerCase()
  return rows.filter((row: any) => {
    const textMatch = !q || `${row.name} ${row.category}`.toLowerCase().includes(q)
    const categoryMatch = productCategory.value === 'All' || row.category === productCategory.value
    return textMatch && categoryMatch
  })
})

async function refreshJobs() {
  if (!app.value) return
  saving.value = true
  try {
    const data = await refreshDemoJobs()
    app.value.data = data
    toast.add({ title: 'Jobs refreshed', color: 'success' })
  } finally {
    saving.value = false
  }
}

async function addDocument() {
  if (!app.value || !documentForm.title.trim()) return
  saving.value = true
  try {
    const row = await importDemoDocument(documentForm)
    app.value.data.documents.unshift(row)
    importModal.value = false
    documentForm.title = ''
    toast.add({ title: 'Document imported', description: row.title, color: 'success' })
  } finally {
    saving.value = false
  }
}

async function saveRetrieval() {
  saving.value = true
  try {
    await saveRetrievalSettings(retrieval)
    if (app.value) app.value.data.settings = { top_k: retrieval.top_k, chunk_size: retrieval.chunk_size }
    toast.add({ title: 'Retrieval settings saved', color: 'success' })
  } finally {
    saving.value = false
  }
}

async function addCustomer() {
  if (!app.value || !customerForm.company.trim()) return
  saving.value = true
  try {
    const row = await createDemoCustomer(customerForm)
    app.value.data.customers.unshift(row)
    customerModal.value = false
    customerForm.company = ''
    customerForm.contact = ''
    toast.add({ title: 'Customer created', description: row.company, color: 'success' })
  } finally {
    saving.value = false
  }
}

async function addProduct() {
  if (!app.value || !productForm.name.trim()) return
  saving.value = true
  try {
    const row = await createDemoProduct(productForm)
    app.value.data.products.unshift(row)
    productModal.value = false
    productForm.name = ''
    toast.add({ title: 'Product created', description: row.name, color: 'success' })
  } finally {
    saving.value = false
  }
}
</script>

<template>
  <div class="space-y-6">
    <USkeleton v-if="loading" class="h-40 w-full" />
    <UAlert v-else-if="error" color="error" title="Unable to load demo" :description="error || undefined" />

    <template v-else-if="app">
      <div class="flex flex-wrap items-start justify-between gap-4">
        <UPageHeader :title="app.name" :description="app.description" />
        <UBadge color="primary" variant="soft">{{ app.category }}</UBadge>
      </div>

      <div v-if="metrics.length" class="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
        <UCard v-for="metric in metrics" :key="metric.label">
          <div class="text-sm text-muted">{{ metric.label }}</div>
          <div class="mt-1 text-2xl font-semibold">{{ metric.value }}</div>
          <div v-if="metric.change" class="mt-1 text-xs text-muted">{{ metric.change }}</div>
        </UCard>
      </div>

      <template v-if="app.slug === 'operations-dashboard'">
        <div class="grid gap-4 xl:grid-cols-2">
          <UCard><template #header><h2 class="font-semibold">API request volume</h2></template><AnimatedLineChart :data="app.data.request_history || []" title="Requests per interval" :replay-key="String(route.params.slug)" /></UCard>
          <UCard><template #header><h2 class="font-semibold">Service health</h2></template><AnimatedBarChart :data="app.data.services || []" title="Health in percent" :replay-key="String(route.params.slug)" /></UCard>
        </div>
        <div class="grid gap-4 xl:grid-cols-[1.4fr_1fr]">
          <UCard><template #header><h2 class="font-semibold">Recent activity</h2></template><UTimeline :items="app.data.activity" /></UCard>
          <UCard><template #header><h2 class="font-semibold">Live health values</h2></template><div class="space-y-4"><div v-for="service in app.data.services" :key="service.name"><div class="mb-1 flex justify-between text-sm"><span>{{ service.name }}</span><span>{{ service.value }}%</span></div><UProgress :model-value="service.value" /></div></div></UCard>
        </div>
        <UCard><template #header><h2 class="font-semibold">Team</h2></template><UTable :data="app.data.users" :columns="columns.users" /></UCard>
      </template>

      <template v-else-if="app.slug === 'knowledge-base'">
        <div class="grid gap-4 xl:grid-cols-[320px_minmax(0,1fr)]">
          <UCard><template #header><h2 class="font-semibold">Collections</h2></template><UTree :items="app.data.tree" /></UCard>
          <UCard><template #header><div class="flex justify-between gap-3"><h2 class="font-semibold">Documents</h2><UButton icon="i-lucide-upload" label="Import" size="sm" @click="importModal = true" /></div></template><UTable :data="app.data.documents" :columns="columns.documents" /></UCard>
        </div>
        <UCard>
          <template #header><div class="flex items-center justify-between"><h2 class="font-semibold">Retrieval settings</h2><UButton size="sm" icon="i-lucide-save" label="Save" :loading="saving" @click="saveRetrieval" /></div></template>
          <div class="grid gap-4 md:grid-cols-3">
            <UFormField label="Embedding model"><USelect v-model="retrieval.embedding_model" :items="app.data.embedding_models" /></UFormField>
            <UFormField label="Top K"><UInputNumber v-model="retrieval.top_k" :min="1" :max="100" /></UFormField>
            <UFormField label="Chunk size"><UInputNumber v-model="retrieval.chunk_size" :min="64" :max="8192" /></UFormField>
          </div>
        </UCard>
        <UModal v-model:open="importModal" title="Import document"><template #body><div class="space-y-4"><UFormField label="Title"><UInput v-model="documentForm.title" placeholder="Architecture Notes.md" /></UFormField><UFormField label="Type"><USelect v-model="documentForm.type" :items="['Markdown','PDF','DOCX']" /></UFormField><UFormField label="Chunks"><UInputNumber v-model="documentForm.chunks" :min="1" /></UFormField></div></template><template #footer><div class="flex justify-end gap-2"><UButton color="neutral" variant="ghost" label="Cancel" @click="importModal=false" /><UButton label="Import" :loading="saving" :disabled="!documentForm.title.trim()" @click="addDocument" /></div></template></UModal>
      </template>

      <template v-else-if="app.slug === 'job-monitor'">
        <UCard><template #header><div class="flex items-center justify-between"><h2 class="font-semibold">Background jobs</h2><UButton icon="i-lucide-refresh-cw" label="Refresh" size="sm" :loading="saving" @click="refreshJobs" /></div></template><UTable :data="app.data.jobs" :columns="columns.jobs" /></UCard>
        <div class="grid gap-4 md:grid-cols-2 xl:grid-cols-3"><UCard v-for="job in app.data.jobs" :key="job.id"><div class="flex items-center justify-between gap-3"><span class="font-medium">{{ job.name }}</span><UBadge variant="soft">{{ job.status }}</UBadge></div><UProgress :model-value="job.progress" class="my-3" /><div class="text-xs text-muted">{{ job.message }}</div></UCard></div>
      </template>

      <template v-else-if="app.slug === 'customer-crm'">
        <div class="flex flex-wrap gap-2"><UInput v-model="customerSearch" icon="i-lucide-search" placeholder="Search customers..." class="min-w-64" /><USelect v-model="customerStatus" :items="['All','Active','Trial','At risk']" /><UButton class="ml-auto" icon="i-lucide-plus" label="New customer" @click="customerModal=true" /></div>
        <UCard><UTable :data="filteredCustomers" :columns="columns.customers" /></UCard>
        <div class="grid gap-4 md:grid-cols-2 xl:grid-cols-3"><UCard v-for="customer in filteredCustomers.slice(0, 3)" :key="customer.id"><div class="flex items-start justify-between"><div><div class="font-semibold">{{ customer.company }}</div><div class="text-sm text-muted">{{ customer.contact }}</div></div><UBadge variant="soft">{{ customer.status }}</UBadge></div><USeparator class="my-4" /><div class="grid grid-cols-2 gap-2 text-sm"><span class="text-muted">Plan</span><span>{{ customer.plan }}</span><span class="text-muted">MRR</span><span>{{ customer.mrr }}</span></div></UCard></div>
        <UModal v-model:open="customerModal" title="New customer"><template #body><div class="grid gap-4"><UFormField label="Company"><UInput v-model="customerForm.company" /></UFormField><UFormField label="Contact"><UInput v-model="customerForm.contact" /></UFormField><UFormField label="Plan"><USelect v-model="customerForm.plan" :items="['Starter','Pro','Enterprise']" /></UFormField><UFormField label="MRR"><UInput v-model="customerForm.mrr" /></UFormField><UFormField label="Status"><USelect v-model="customerForm.status" :items="['Active','Trial','At risk']" /></UFormField></div></template><template #footer><div class="flex justify-end gap-2"><UButton color="neutral" variant="ghost" label="Cancel" @click="customerModal=false" /><UButton label="Create" :loading="saving" :disabled="!customerForm.company.trim()" @click="addCustomer" /></div></template></UModal>
      </template>

      <template v-else-if="app.slug === 'product-catalog'">
        <div class="flex flex-wrap gap-2"><UInput v-model="productSearch" icon="i-lucide-search" placeholder="Search products..." class="min-w-64" /><USelect v-model="productCategory" :items="app.data.categories" /><UButton class="ml-auto" icon="i-lucide-plus" label="New product" @click="productModal=true" /></div>
        <div class="grid gap-4 sm:grid-cols-2 xl:grid-cols-4"><UCard v-for="product in filteredProducts" :key="product.id"><div class="mb-3 flex size-10 items-center justify-center rounded-lg bg-elevated"><UIcon name="i-lucide-package" class="size-5 text-primary" /></div><div class="font-semibold">{{ product.name }}</div><div class="text-sm text-muted">{{ product.category }}</div><div class="mt-4 flex items-center justify-between"><span class="text-lg font-semibold">{{ product.price }}</span><UBadge variant="soft">{{ product.stock }} in stock</UBadge></div></UCard></div>
        <UCard><UTable :data="filteredProducts" :columns="columns.products" /></UCard>
        <UModal v-model:open="productModal" title="New product"><template #body><div class="grid gap-4"><UFormField label="Name"><UInput v-model="productForm.name" /></UFormField><UFormField label="Category"><USelect v-model="productForm.category" :items="app.data.categories.filter((x:string)=>x !== 'All')" /></UFormField><UFormField label="Price"><UInput v-model="productForm.price" /></UFormField><UFormField label="Stock"><UInputNumber v-model="productForm.stock" :min="0" /></UFormField><UFormField label="Status"><USelect v-model="productForm.status" :items="['Draft','Active']" /></UFormField></div></template><template #footer><div class="flex justify-end gap-2"><UButton color="neutral" variant="ghost" label="Cancel" @click="productModal=false" /><UButton label="Create" :loading="saving" :disabled="!productForm.name.trim()" @click="addProduct" /></div></template></UModal>
      </template>
    </template>
  </div>
</template>
