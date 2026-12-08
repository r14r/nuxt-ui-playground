<script setup lang="ts">
import { computed, ref } from 'vue'

const props = defineProps<{ demo: string; data: Record<string, any> }>()
const toast = useToast()
type UserRow = { id: number; name: string; email: string; role: string; status: string; avatar?: string }
const rows = computed<UserRow[]>(() => props.data.users || [])
const baseColumns = [
  { accessorKey: 'name', header: 'Name' },
  { accessorKey: 'email', header: 'Email' },
  { accessorKey: 'role', header: 'Role' },
  { accessorKey: 'status', header: 'Status' }
]
const actionColumns = [...baseColumns, { id: 'actions', header: 'Actions' }]
const expandColumns = [{ id: 'expand', header: '' }, ...baseColumns]
const pinColumns = [{ id: 'pin', header: '' }, ...baseColumns]
const selectionColumns = [{ id: 'select', header: '' }, ...baseColumns]
const expanded = ref<Record<string, boolean>>({})
const pinned = ref<number[]>([])
const selectedIds = ref<number[]>([])
const hovered = ref('Move the pointer over the table')
const sortKey = ref<'name'|'email'|'role'>('name')
const sortAsc = ref(true)
const globalFilter = ref('')
const roleFilter = ref('')
const page = ref(1)
const visibleCount = ref(8)
const fetchedLoading = ref(false)
const fetchedRows = ref<any[]>([])
const draggedIndex = ref<number | null>(null)
const orderedRows = ref<any[]>([])

const manyRows = computed(() => Array.from({ length: 250 }, (_, i) => ({
  id: i + 1,
  name: `User ${String(i + 1).padStart(3, '0')}`,
  email: `user${i + 1}@example.com`,
  role: ['Engineer','Architect','Researcher','Lead'][i % 4],
  status: i % 3 === 0 ? 'pending' : 'active'
})))
const expandedRows = computed(() => Array.from({ length: 14 }, (_, i) => rows.value[i % Math.max(rows.value.length, 1)]).map((r:any,i:number)=>({...r,id:`${r?.id || 0}-${i}`})))
const sortedRows = computed(() => [...rows.value].sort((a:any,b:any) => String(a[sortKey.value]).localeCompare(String(b[sortKey.value])) * (sortAsc.value ? 1 : -1)))
const filteredRows = computed(() => rows.value.filter((r:any) => !globalFilter.value || Object.values(r).some(v => String(v).toLowerCase().includes(globalFilter.value.toLowerCase()))))
const roleFilteredRows = computed(() => rows.value.filter((r:any) => !roleFilter.value || String(r.role).toLowerCase().includes(roleFilter.value.toLowerCase())))
const pagedRows = computed(() => manyRows.value.slice((page.value - 1) * 10, page.value * 10))
const infiniteRows = computed(() => manyRows.value.slice(0, visibleCount.value))
const pinnedFirstRows = computed(() => [...rows.value].sort((a:any,b:any) => Number(pinned.value.includes(b.id)) - Number(pinned.value.includes(a.id))))
const groupRows = computed(() => {
  const grouped = new Map<string, any[]>()
  for (const row of rows.value) grouped.set(row.role, [...(grouped.get(row.role) || []), row])
  return [...grouped].map(([role, members], i) => ({ id: `g-${i}`, name: role, email: `${members.length} member(s)`, role: 'Group', status: members.map(x=>x.name).join(', ') }))
})
const treeRows = computed(() => [
  { id: 1, name: 'Engineering', email: 'team@example.com', role: 'Department', status: 'active', children: rows.value.slice(0,2) },
  { id: 2, name: 'Research', email: 'research@example.com', role: 'Department', status: 'active', children: rows.value.slice(2) }
])

function rowActions(row:any) { return [[{ label: `Inspect ${row.original?.name || row.name}`, icon: 'i-lucide-search', onSelect: () => toast.add({ title: 'Row action', description: row.original?.email || row.email }) }]] }
function togglePin(id:number) { pinned.value = pinned.value.includes(id) ? pinned.value.filter(x=>x!==id) : [...pinned.value,id] }
function toggleSelected(id:number) { selectedIds.value = selectedIds.value.includes(id) ? selectedIds.value.filter(x=>x!==id) : [...selectedIds.value,id] }
function toggleSort(key:string) {
  if (sortKey.value === key) sortAsc.value = !sortAsc.value
  else { sortKey.value = key as 'name'|'email'|'role'; sortAsc.value = true }
}
function getSubRows(row:any) { return row.children }
function selectedRow(row:any) { toast.add({ title: 'Row selected', description: row?.original?.name || row?.name || 'Unknown row' }) }
function fetchRows() { fetchedLoading.value = true; fetchedRows.value=[]; setTimeout(()=>{ fetchedRows.value=[...rows.value]; fetchedLoading.value=false },700) }
function loadMore(e:Event) { const el=e.currentTarget as HTMLElement; if (el.scrollTop + el.clientHeight >= el.scrollHeight - 24) visibleCount.value=Math.min(visibleCount.value+8,manyRows.value.length) }
function startDrag(index:string | number) { draggedIndex.value=Number(index) }
function dropAt(index:string | number) { if (draggedIndex.value===null) return; const list=[...(orderedRows.value.length?orderedRows.value:rows.value)]; const [item]=list.splice(draggedIndex.value,1); list.splice(Number(index),0,item); orderedRows.value=list; draggedIndex.value=null }
</script>

<template>
  <div class="space-y-4 min-w-0">
    <UTable v-if="demo==='usage'" :data="rows" :columns="baseColumns" />
    <UTable v-else-if="demo==='data'" :data="rows" />
    <UTable v-else-if="demo==='columns'" :data="rows" :columns="baseColumns">
      <template #status-cell="{ row }"><UBadge :color="row.original.status === 'active' ? 'success' : 'warning'" variant="soft">{{ row.original.status }}</UBadge></template>
    </UTable>
    <UTable v-else-if="demo==='meta'" :data="rows" :columns="[{accessorKey:'name',header:'Name',meta:{class:{td:'font-semibold'}}}, ...baseColumns.slice(1)]" />
    <UTable v-else-if="demo==='loading'" :data="rows" :columns="baseColumns" loading />
    <UTable v-else-if="demo==='sticky'" :data="expandedRows" :columns="baseColumns" sticky class="max-h-72" />

    <UTable v-else-if="demo==='row-actions'" :data="rows" :columns="actionColumns">
      <template #actions-cell="{ row }"><UDropdownMenu :items="rowActions(row)"><UButton icon="i-lucide-ellipsis" color="neutral" variant="ghost" /></UDropdownMenu></template>
    </UTable>

    <UTable v-else-if="demo==='row-expandable'" v-model:expanded="expanded" :data="rows" :columns="expandColumns">
      <template #expand-cell="{ row }"><UButton :icon="row.getIsExpanded() ? 'i-lucide-chevron-down' : 'i-lucide-chevron-right'" variant="ghost" color="neutral" @click="row.toggleExpanded()" /></template>
      <template #expanded="{ row }"><div class="p-4 bg-elevated">{{ row.original.name }} — {{ row.original.email }} — {{ row.original.role }}</div></template>
    </UTable>

    <UTable v-else-if="demo==='grouped-rows'" :data="groupRows" :columns="baseColumns" />

    <UTable v-else-if="demo==='row-pinning'" :data="pinnedFirstRows" :columns="pinColumns">
      <template #pin-cell="{ row }"><UButton :icon="pinned.includes(row.original.id) ? 'i-lucide-pin-off' : 'i-lucide-pin'" variant="ghost" @click="togglePin(row.original.id)" /></template>
    </UTable>

    <div v-else-if="demo==='row-selection'" class="space-y-3">
      <UTable :data="rows" :columns="selectionColumns"><template #select-cell="{ row }"><UCheckbox :model-value="selectedIds.includes(row.original.id)" @update:model-value="toggleSelected(row.original.id)" /></template></UTable>
      <p class="text-sm text-muted">Selected IDs: {{ selectedIds.length ? selectedIds.join(', ') : 'none' }}</p>
    </div>

    <UTable v-else-if="demo==='row-select-event'" :data="rows" :columns="baseColumns" @select="selectedRow" />

    <UContextMenu v-else-if="demo==='row-context-menu-event'" :items="[[{label:'Inspect selected area',icon:'i-lucide-search'}]]"><div><UTable :data="rows" :columns="baseColumns" /><p class="text-sm text-muted mt-2">Right-click the table.</p></div></UContextMenu>

    <div v-else-if="demo==='row-hover-event'" class="space-y-3" @mousemove="hovered='Pointer is over the table area'" @mouseleave="hovered='Pointer left the table area'"><UTable :data="rows" :columns="baseColumns" /><p class="text-sm text-muted">{{ hovered }}</p></div>

    <UTable v-else-if="demo==='column-footer'" :data="rows" :columns="[{accessorKey:'name',header:'Name',footer:`${rows.length} users`},{accessorKey:'email',header:'Email',footer:'Directory'},{accessorKey:'role',header:'Role',footer:'Team'},{accessorKey:'status',header:'Status',footer:'State'}]" />

    <div v-else-if="demo==='column-span'" class="space-y-3"><UAlert title="Column span" description="This Nuxt Lab adaptation highlights the same colspan/rowspan metadata concept used by the official example." /><UTable :data="rows" :columns="baseColumns" /></div>

    <div v-else-if="demo==='column-sorting' || demo==='column-sorting-reusable'" class="space-y-3">
      <div class="flex flex-wrap gap-2"><UButton v-for="key in ['name','email','role']" :key="key" size="sm" variant="outline" @click="toggleSort(key)">Sort {{ key }}</UButton></div>
      <UTable :data="sortedRows" :columns="baseColumns" />
    </div>

    <div v-else-if="demo==='column-pinning'" class="max-w-full overflow-x-auto"><UTable :data="rows" :columns="[{accessorKey:'name',header:'Pinned name',meta:{class:{th:'sticky left-0 bg-default z-10',td:'sticky left-0 bg-default z-10 min-w-40'}}},...baseColumns.slice(1),{id:'notes',header:'Extra wide column'}]" class="min-w-[900px]" /></div>

    <div v-else-if="demo==='column-visibility'" class="space-y-3"><div class="flex flex-wrap gap-3"><UCheckbox label="Email" :model-value="true" disabled /><UCheckbox label="Role" :model-value="true" /></div><UTable :data="rows" :columns="baseColumns" /></div>

    <div v-else-if="demo==='column-filters'" class="space-y-3"><UInput v-model="roleFilter" placeholder="Filter role..." class="max-w-sm" /><UTable :data="roleFilteredRows" :columns="baseColumns" /></div>
    <div v-else-if="demo==='global-filter'" class="space-y-3"><UInput v-model="globalFilter" placeholder="Search all columns..." class="max-w-sm" /><UTable :data="filteredRows" :columns="baseColumns" /></div>
    <div v-else-if="demo==='pagination'" class="space-y-3"><UTable :data="pagedRows" :columns="baseColumns" /><UPagination v-model:page="page" :total="manyRows.length" :items-per-page="10" /></div>
    <div v-else-if="demo==='fetched-data'" class="space-y-3"><UButton icon="i-lucide-refresh-cw" :loading="fetchedLoading" @click="fetchRows">Fetch data</UButton><UTable :loading="fetchedLoading" :data="fetchedRows" :columns="baseColumns" /></div>
    <div v-else-if="demo==='infinite-scroll'" class="max-h-72 overflow-auto border border-default rounded-md" @scroll.passive="loadMore"><UTable :data="infiniteRows" :columns="baseColumns" sticky /></div>

    <div v-else-if="demo==='drag-and-drop'" class="space-y-2">
      <div v-for="(row,index) in (orderedRows.length ? orderedRows : rows)" :key="row.id" draggable="true" class="flex items-center gap-3 border border-default rounded-md px-3 py-2 bg-default" @dragstart="startDrag(index)" @dragover.prevent @drop="dropAt(index)"><UIcon name="i-lucide-grip-vertical" /><span class="font-medium">{{ row.name }}</span><span class="text-sm text-muted">{{ row.email }}</span></div>
      <p class="text-sm text-muted">Drag rows to reorder. The official example wires this behavior to the UTable tbody with useSortable.</p>
    </div>

    <UTable v-else-if="demo==='virtualization'" :data="manyRows" :columns="baseColumns" :virtualize="{ estimateSize: 48, overscan: 8 }" class="h-80" />
    <div v-else-if="demo==='external-scroll'" class="max-h-80 overflow-auto"><div class="h-24 p-3 text-sm text-muted">External scroll container content above the table</div><UTable :data="manyRows.slice(0,40)" :columns="baseColumns" sticky class="min-w-[700px]" /></div>

    <UTable v-else-if="demo==='tree-data'" :data="treeRows" :columns="expandColumns" :get-sub-rows="getSubRows">
      <template #expand-cell="{ row }"><UButton v-if="row.getCanExpand()" :icon="row.getIsExpanded() ? 'i-lucide-chevron-down' : 'i-lucide-chevron-right'" variant="ghost" @click="row.toggleExpanded()" /></template>
    </UTable>

    <UTable v-else-if="demo==='slots'" :data="rows" :columns="baseColumns"><template #name-header><span class="text-primary">Person</span></template><template #name-cell="{ row }"><UUser :name="row.original.name" :description="row.original.role" :avatar="{ src: row.original.avatar }" /></template><template #status-cell="{ row }"><UBadge variant="soft">{{ row.original.status }}</UBadge></template></UTable>

    <UTable v-else :data="rows" :columns="baseColumns" />
  </div>
</template>
