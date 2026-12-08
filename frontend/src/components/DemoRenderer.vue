<script setup lang="ts">
import { computed, ref, shallowRef } from 'vue'
import { Time } from '@internationalized/date'
import { en, de } from '@nuxt/ui/locale'
import AsyncPromptSample from './AsyncPromptSample.vue'
import AccordionDemoRenderer from './AccordionDemoRenderer.vue'
import TableDemoRenderer from './TableDemoRenderer.vue'
import type { ComponentDemo } from '../types'
import OfficialDemoRenderer from './OfficialDemoRenderer.vue'

const props=defineProps<{ name:string; slug?:string; data:Record<string,any>; demo?:string; sourceBacked?:boolean; metadata?:ComponentDemo }>()
const toast = useToast()
const text=ref('Nuxt UI')
const checked=ref(true)
const selected=ref('Vue 3')
const tags=ref(['Vue 3','Nuxt UI'])
const progress=ref(68)
const modal=ref(false)
const drawerOpen=ref(false)
const slideoverOpen=ref(false)
const actionCount=ref(0)
const page=ref(2)
const step=ref(0)
const rating=ref(4)
const slider=ref(42)
const time=shallowRef(new Time(14, 30))
const color=ref('#00dc82')
const selectedDate=ref<any>()
const pin=ref<string[]>([])
const commandSearch=ref('')
const selectedList=ref('Vue 3')
const editorValue=ref('<p>Hello from Nuxt UI Editor</p>')
const locale=ref('en')

function action(label:string) {
  actionCount.value += 1
  toast.add({ title: label, description: `Action executed ${actionCount.value} time(s).`, color: 'success' })
}
function submitForm() { action(`Saved: ${text.value}`) }
const dropdownItems=[[{label:'Edit',icon:'i-lucide-pencil',onSelect:()=>action('Edit selected')},{label:'Delete',icon:'i-lucide-trash',onSelect:()=>action('Delete selected')}]]
const contextItems=[[{label:'Copy',icon:'i-lucide-copy',onSelect:()=>action('Copied')},{label:'Inspect',icon:'i-lucide-search',onSelect:()=>action('Inspect selected')}]]
const options=computed(()=>props.data.options || ['Vue 3','Nuxt UI','FastAPI'])
const selectItems=computed(()=>options.value.map((label:string)=>({ label, value: label })))
const columns=[{accessorKey:'name',header:'Name'},{accessorKey:'email',header:'Email'},{accessorKey:'role',header:'Role'},{accessorKey:'status',header:'Status'}]
const nav=[{label:'Dashboard',icon:'i-lucide-layout-dashboard'},{label:'Components',icon:'i-lucide-box'},{label:'Apps',icon:'i-lucide-app-window'}]
const accordionItems=computed(()=>options.value.map((x:string,i:number)=>({label:x,content:`Example section ${i+1}`})))
const timelineItems=computed(()=>(props.data.timeline || [
  {date:'Today',title:'Nuxt UI demo',description:'Interactive component example'},
  {date:'Yesterday',title:'FastAPI connected',description:'Backend payload loaded'}
]))
const pageLinks=[{label:'Overview',to:'#overview',icon:'i-lucide-house'},{label:'API',to:'#api',icon:'i-lucide-code'}]
const blogPosts=[
  {title:'Nuxt UI with Vue',description:'Build modern Vue interfaces with Nuxt UI.',date:'Aug 29, 2026',to:'#',image:'https://picsum.photos/640/360?1'},
  {title:'FastAPI backend',description:'Serve typed application data from Python.',date:'Aug 28, 2026',to:'#',image:'https://picsum.photos/640/360?2'}
]
const pricingPlans=[
  {title:'Community',price:'€0',description:'For prototypes and demos',features:['Vue 3','Nuxt UI','FastAPI']},
  {title:'Pro',price:'€29',description:'For production teams',features:['Everything in Community','Priority support','Advanced demos'],highlight:true}
]
const commandGroups=computed(()=>[{id:'components',label:'Components',items:options.value.map((label:string)=>({label,icon:'i-lucide-box'}))}])
const footerColumns=[{label:'Product',children:[{label:'Components',to:'#'},{label:'Apps',to:'#'}]},{label:'Resources',children:[{label:'Docs',to:'https://ui.nuxt.com'},{label:'GitHub',to:'https://github.com/nuxt/ui'}]}]
const reasoningText='I am comparing the retrieved context, selecting the relevant facts, and preparing a concise answer.'
const toolInvocation={type:'tool-invocation',toolCallId:'demo',toolName:'search',state:'output-available',input:{query:'Nuxt UI'},output:{results:3}}
</script>

<template>
  <div class="space-y-4 min-w-0">
    <OfficialDemoRenderer v-if="sourceBacked && slug && demo" :slug="slug" :demo="demo" :metadata="metadata" />

    <template v-else>
    <!-- Layout -->
    <template v-if="name==='App'"><UApp><UCard><p>UApp provides toast, tooltip and overlay context.</p><UButton class="mt-3" @click="action('UApp toast')">Test toast</UButton></UCard></UApp></template>
    <template v-else-if="name==='Chart'"><UChart :data="[{ month: 'Jan', total: 42 }, { month: 'Feb', total: 68 }, { month: 'Mar', total: 55 }]" index="month" :categories="[{ key: 'total', label: 'Total' }]" /></template>
    <template v-else-if="name==='ChatAttachment'"><UChatAttachment name="report.pdf" type="application/pdf" /></template>
    <template v-else-if="name==='Toggle'"><UToggle v-model="checked" icon="i-lucide-bold" aria-label="Bold" /></template>
    <template v-else-if="name==='ToggleGroup'"><UToggleGroup :items="[{ value: 'left', icon: 'i-lucide-align-left' }, { value: 'center', icon: 'i-lucide-align-center' }]" /></template>
    <template v-else-if="name==='Container'"><UContainer class="border border-default rounded-lg py-6"><p>Centered content constrained by <code>UContainer</code>.</p></UContainer></template>
    <template v-else-if="name==='Error'"><UError :error="{ statusCode:404, statusMessage:'Demo page not found', message:'This is a live UError example.' }" :clear="{ label:'Return to catalog', to:'/' }"/></template>
    <template v-else-if="name==='Footer'"><UFooter><template #left><span>Nuxt Lab</span></template><UNavigationMenu :items="nav"/><template #right><UButton icon="i-lucide-github" color="neutral" variant="ghost"/></template></UFooter></template>
    <template v-else-if="name==='Header'"><UHeader title="Nuxt Lab"><UNavigationMenu :items="nav"/><template #right><UButton icon="i-lucide-search" color="neutral" variant="ghost" @click="action('Search')"/></template></UHeader></template>
    <template v-else-if="name==='Main'"><UMain><UCard><p>UMain expands to the available viewport height.</p></UCard></UMain></template>
    <template v-else-if="name==='Sidebar'"><div class="h-72 border border-default rounded-lg overflow-hidden"><USidebar class="h-full"><UNavigationMenu orientation="vertical" :items="nav"/></USidebar></div></template>
    <template v-else-if="name==='Splitter'"><USplitter :items="[{slot:'left',defaultSize:40,minSize:20},{slot:'right',defaultSize:60,minSize:20}]" class="h-64 border border-default rounded-lg"><template #left><div class="p-4">Resizable left panel</div></template><template #right><div class="p-4">Resizable right panel</div></template></USplitter></template>
    <template v-else-if="name==='Theme'"><UTheme :ui="{ button: { base:'font-bold' } }"><UButton @click="action('Themed action')">Themed child</UButton></UTheme></template>

    <!-- Element -->
    <template v-else-if="name==='Alert'"><UAlert title="Backend data loaded" :description="data.description" color="success" icon="i-lucide-circle-check" close/></template>
    <template v-else-if="name==='Avatar'"><UAvatar :src="data.users?.[0]?.avatar" :alt="data.users?.[0]?.name" size="xl"/></template>
    <template v-else-if="name==='AvatarGroup'"><UAvatarGroup size="lg" :max="3"><UAvatar v-for="u in data.users" :key="u.id" :src="u.avatar" :alt="u.name"/></UAvatarGroup></template>
    <template v-else-if="name==='Badge'"><div class="flex gap-2"><UBadge>Default</UBadge><UBadge color="success">Active</UBadge><UBadge color="warning">Pending</UBadge></div></template>
    <template v-else-if="name==='Banner'"><UBanner title="Nuxt UI component catalog" icon="i-lucide-megaphone" close/></template>
    <template v-else-if="name==='Button'"><div class="flex flex-wrap gap-2"><UButton @click="action('Primary clicked')">Primary</UButton><UButton color="neutral" variant="outline" @click="action('Outline clicked')">Outline</UButton><UButton loading>Loading</UButton><UButton icon="i-lucide-plus" square @click="action('Add clicked')"/></div></template>
    <template v-else-if="name==='Calendar'"><UCalendar v-model="selectedDate" class="border border-default rounded-lg p-2"/></template>
    <template v-else-if="name==='Card'"><UCard><template #header><strong>Sample card</strong></template>{{data.description}}<template #footer><UButton size="sm" @click="action('Card action')">Action</UButton></template></UCard></template>
    <template v-else-if="name==='Chip'"><UChip text="4" color="error"><UButton color="neutral" variant="outline" @click="action('Notifications opened')">Notifications</UButton></UChip></template>
    <template v-else-if="name==='Collapsible'"><UCollapsible><UButton label="Toggle details" color="neutral" variant="outline"/><template #content><div class="p-4 border border-default rounded-lg mt-2">{{data.description}}</div></template></UCollapsible></template>
    <template v-else-if="name==='FieldGroup'"><UFieldGroup><UInput v-model="text"/><UButton @click="action('Search submitted')">Search</UButton></UFieldGroup></template>
    <template v-else-if="name==='Icon'"><div class="flex gap-4 text-3xl"><UIcon name="i-lucide-rocket"/><UIcon name="i-lucide-server"/><UIcon name="i-lucide-bot"/></div></template>
    <template v-else-if="name==='Kbd'"><div class="flex items-center gap-2"><UKbd value="meta"/><span>+</span><UKbd>K</UKbd></div></template>
    <template v-else-if="name==='Progress'"><div class="space-y-2"><UProgress v-model="progress"/><USlider v-model="progress"/></div></template>
    <template v-else-if="name==='ProgressGroup'"><UProgressGroup :max="100"><UProgress :model-value="42"/><UProgress :model-value="26" color="success"/><UProgress :model-value="16" color="warning"/></UProgressGroup></template>
    <template v-else-if="name==='Separator'"><div>Section A<USeparator label="OR" class="my-4"/>Section B</div></template>
    <template v-else-if="name==='Skeleton'"><div class="space-y-2"><USkeleton class="h-6 w-1/3"/><USkeleton class="h-24 w-full"/></div></template>

    <!-- Form -->
    <template v-else-if="name==='Checkbox'"><UCheckbox v-model="checked" label="Enabled"/></template>
    <template v-else-if="name==='CheckboxGroup'"><UCheckboxGroup v-model="tags" :items="options"/></template>
    <template v-else-if="name==='ColorPicker'"><div class="space-y-2"><UColorPicker v-model="color"/><UKbd>{{ color }}</UKbd></div></template>
    <template v-else-if="name==='FileUpload'"><UFileUpload multiple label="Drop files here" description="Select or drop multiple files." class="min-h-48"/></template>
    <template v-else-if="name==='Form' || name==='FormField'"><UForm :state="{name:text}" @submit="submitForm"><UFormField label="Project name" name="name" required><UInput v-model="text"/></UFormField><UButton type="submit" class="mt-3">Save</UButton></UForm></template>
    <template v-else-if="name==='Input'"><UInput v-model="text" placeholder="Enter text" icon="i-lucide-search"/></template>
    <template v-else-if="name==='InputDate'"><UInputDate v-model="selectedDate"/></template>
    <template v-else-if="name==='InputMenu'"><UInputMenu v-model="selected" :items="options"/></template>
    <template v-else-if="name==='InputNumber'"><UInputNumber v-model="progress" :min="0" :max="100"/></template>
    <template v-else-if="name==='InputRating'"><UInputRating v-model="rating"/></template>
    <template v-else-if="name==='InputTags'"><UInputTags v-model="tags" placeholder="Add tags"/></template>
    <template v-else-if="name==='InputTime'"><UInputTime v-model="time"/></template>
    <template v-else-if="name==='Listbox'"><div class="max-w-sm"><UListbox v-model="selectedList" :items="options"/><p class="text-sm text-muted mt-2">Selected: {{selectedList}}</p></div></template>
    <template v-else-if="name==='PinInput'"><UPinInput v-model="pin" :length="6"/></template>
    <template v-else-if="name==='RadioGroup'"><URadioGroup v-model="selected" :items="options"/></template>
    <template v-else-if="name==='Select'"><USelect v-model="selected" :items="options"/></template>
    <template v-else-if="name==='SelectMenu'"><USelectMenu v-model="selected" :items="options" searchable/></template>
    <template v-else-if="name==='Slider'"><div class="space-y-2"><USlider v-model="slider"/><span>{{slider}}</span></div></template>
    <template v-else-if="name==='Switch'"><USwitch v-model="checked" label="Enabled"/></template>
    <template v-else-if="name==='Textarea'"><UTextarea v-model="text" autoresize :rows="5"/></template>

    <!-- Data -->
    <template v-else-if="name==='Accordion'"><AccordionDemoRenderer :demo="demo || 'usage'" /></template>
    <template v-else-if="name==='Carousel'"><UCarousel v-slot="{ item }" :items="options" arrows dots class="max-w-xl"><UCard class="m-2 h-32 flex items-center justify-center"><strong>{{item}}</strong></UCard></UCarousel></template>
    <template v-else-if="name==='Empty'"><UEmpty title="No results" description="Try another filter or create your first item." icon="i-lucide-database"><template #actions><UButton @click="action('Create item')">Create item</UButton></template></UEmpty></template>
    <template v-else-if="name==='Marquee'"><UMarquee pause-on-hover><UBadge v-for="x in [...options,...options]" :key="x+Math.random()" class="mx-3">{{x}}</UBadge></UMarquee></template>
    <template v-else-if="name==='ScrollArea'"><UScrollArea class="h-48 w-full border border-default rounded-lg"><div class="p-4 space-y-3"><p v-for="i in 30" :key="i">Scrollable row {{i}}</p></div></UScrollArea></template>
    <template v-else-if="name==='Table'"><TableDemoRenderer :demo="demo || 'usage'" :data="data" /></template>
    <template v-else-if="name==='Timeline'"><UTimeline :items="timelineItems"/></template>
    <template v-else-if="name==='Tree'"><UTree :items="data.tree || [{label:'Nuxt Lab',children:[{label:'Frontend'},{label:'Backend'}]}]"/></template>
    <template v-else-if="name==='User'"><UUser :name="data.users?.[0]?.name" :description="data.users?.[0]?.email" :avatar="{src:data.users?.[0]?.avatar}"/></template>

    <!-- Navigation -->
    <template v-else-if="name==='Breadcrumb'"><UBreadcrumb :items="[{label:'Home',to:'/'},{label:'Components'},{label:name}]"/></template>
    <template v-else-if="name==='CommandPalette'"><UCommandPalette v-model:search-term="commandSearch" :groups="commandGroups" class="border border-default rounded-lg"/></template>
    <template v-else-if="name==='FooterColumns'"><UFooterColumns :columns="footerColumns"/></template>
    <template v-else-if="name==='Link'"><div class="flex gap-4"><ULink to="/">Internal link</ULink><ULink to="https://ui.nuxt.com" target="_blank">External link</ULink></div></template>
    <template v-else-if="name==='NavigationMenu'"><UNavigationMenu :items="nav"/></template>
    <template v-else-if="name==='Pagination'"><div class="space-y-2"><UPagination v-model:page="page" :total="100" :items-per-page="10"/><div class="text-sm text-muted">Current page: {{ page }}</div></div></template>
    <template v-else-if="name==='Stepper'"><UStepper v-model="step" :items="options.slice(0,3).map((x:string)=>({title:x,description:'Configured'}))"/></template>
    <template v-else-if="name==='Tabs'"><UTabs :items="options.map((x:string)=>({label:x,content:'Content for '+x}))"/></template>

    <!-- Overlay -->
    <template v-else-if="name==='ContextMenu'"><UContextMenu :items="contextItems"><div class="border border-dashed border-default rounded-lg p-12 text-center">Right-click this area</div></UContextMenu></template>
    <template v-else-if="name==='Drawer'"><UButton @click="drawerOpen=true">Open drawer</UButton><UDrawer v-model:open="drawerOpen" title="Live drawer"><template #body><div class="p-4">{{data.description}}</div></template></UDrawer></template>
    <template v-else-if="name==='DropdownMenu'"><UDropdownMenu :items="dropdownItems"><UButton label="Actions" trailing-icon="i-lucide-chevron-down"/></UDropdownMenu></template>
    <template v-else-if="name==='Modal'"><UButton @click="modal=true">Open modal</UButton><UModal v-model:open="modal" title="FastAPI data"><template #body>{{data.description}}</template></UModal></template>
    <template v-else-if="name==='Popover'"><UPopover><UButton>Open popover</UButton><template #content><div class="p-4">{{data.description}}</div></template></UPopover></template>
    <template v-else-if="name==='Slideover'"><UButton @click="slideoverOpen=true">Open slideover</UButton><USlideover v-model:open="slideoverOpen" title="Live slideover"><template #body><div class="p-4">{{data.description}}</div></template></USlideover></template>
    <template v-else-if="name==='Toast'"><UButton @click="action('Toast example')">Show toast</UButton></template>
    <template v-else-if="name==='Tooltip'"><UTooltip text="Tooltip content"><UButton>Hover me</UButton></UTooltip></template>

    <!-- Page -->
    <template v-else-if="name==='AuthForm'"><UAuthForm title="Welcome back" description="Sign in to Nuxt Lab" icon="i-lucide-lock" :fields="[{name:'email',type:'text',label:'Email',placeholder:'you@example.com',required:true},{name:'password',type:'password',label:'Password',required:true}]" @submit="action('Auth submitted')"/></template>
    <template v-else-if="name==='BlogPost'"><UBlogPost v-bind="blogPosts[0]"/></template>
    <template v-else-if="name==='BlogPosts'"><UBlogPosts><UBlogPost v-for="post in blogPosts" :key="post.title" v-bind="post"/></UBlogPosts></template>
    <template v-else-if="name==='ChangelogVersion'"><UChangelogVersion title="v0.6.1" date="2026-08-29" description="Complete component live-demo coverage."/></template>
    <template v-else-if="name==='ChangelogVersions'"><UChangelogVersions><UChangelogVersion title="v0.6.1" date="2026-08-29" description="Component demos"/><UChangelogVersion title="v0.6.0" date="2026-08-29" description="AI demo apps"/></UChangelogVersions></template>
    <template v-else-if="name==='Page'"><UPage><template #left><UPageAside><UNavigationMenu orientation="vertical" :items="nav"/></UPageAside></template><UPageBody><UPageHeader title="Nuxt Lab page" description="Three-column page layout demo."/><p>Page body content.</p></UPageBody></UPage></template>
    <template v-else-if="name==='PageAnchors'"><UPageAnchors :links="pageLinks"/></template>
    <template v-else-if="name==='PageAside'"><UPageAside><UNavigationMenu orientation="vertical" :items="nav"/></UPageAside></template>
    <template v-else-if="name==='PageBody'"><UPageBody><h2 class="text-xl font-semibold">Page body</h2><p>{{data.description}}</p></UPageBody></template>
    <template v-else-if="name==='PageCard'"><UPageCard title="API-backed card" :description="data.description" icon="i-lucide-server"/></template>
    <template v-else-if="name==='PageColumns'"><UPageColumns><UPageCard v-for="x in options" :key="x" :title="x" description="Column item"/></UPageColumns></template>
    <template v-else-if="name==='PageCTA'"><UPageCTA title="Build with Nuxt UI" description="Open-source Vue components for modern applications." variant="soft"><template #links><UButton @click="action('Get started')">Get started</UButton></template></UPageCTA></template>
    <template v-else-if="name==='PageFeature'"><UPageFeature title="Typed" description="Vue 3 + TypeScript" icon="i-lucide-code"/></template>
    <template v-else-if="name==='PageGrid'"><UPageGrid><UPageCard v-for="x in options" :key="x" :title="x" description="Sample item"/></UPageGrid></template>
    <template v-else-if="name==='PageHeader'"><UPageHeader :title="data.title" :description="data.description"><template #links><UButton @click="action('Header action')">Action</UButton></template></UPageHeader></template>
    <template v-else-if="name==='PageHero'"><UPageHero title="Modern Vue frontend" description="Nuxt UI rendered inside a plain Vue 3/Vite application." headline="FastAPI + Docker"><template #links><UButton @click="action('Explore')">Explore</UButton></template></UPageHero></template>
    <template v-else-if="name==='PageLinks'"><UPageLinks title="On this page" :links="pageLinks"/></template>
    <template v-else-if="name==='PageList'"><UPageList><UPageCard v-for="x in options" :key="x" :title="x" description="List item" variant="subtle"/></UPageList></template>
    <template v-else-if="name==='PageLogos'"><UPageLogos title="Powered by"><div class="flex gap-8 items-center text-xl font-semibold"><span>Vue</span><span>Nuxt UI</span><span>FastAPI</span><span>Ollama</span></div></UPageLogos></template>
    <template v-else-if="name==='PageSection'"><UPageSection title="Feature section" description="A responsive page section"><UPageGrid><UPageCard title="Fast" description="Vite powered"/><UPageCard title="Typed" description="TypeScript"/></UPageGrid></UPageSection></template>
    <template v-else-if="name==='PricingPlan'"><UPricingPlan v-bind="pricingPlans[0]"/></template>
    <template v-else-if="name==='PricingPlans'"><UPricingPlans><UPricingPlan v-for="plan in pricingPlans" :key="plan.title" v-bind="plan"/></UPricingPlans></template>
    <template v-else-if="name==='PricingTable'"><UPricingTable :tiers="pricingPlans.map(p => ({ id: p.title, title: p.title, price: p.price }))" :sections="[{title:'Platform',features:[{title:'Vue 3',tiers:{Community:true,Pro:true}},{title:'Priority support',tiers:{Community:false,Pro:true}}]}]"/></template>

    <!-- Dashboard -->
    <template v-else-if="name==='DashboardGroup'"><div class="h-72 border border-default rounded-lg overflow-hidden"><UDashboardGroup><UDashboardSidebar><UNavigationMenu orientation="vertical" :items="nav"/></UDashboardSidebar><UDashboardPanel><UDashboardNavbar title="Dashboard group"/><div class="p-4">Resizable dashboard workspace</div></UDashboardPanel></UDashboardGroup></div></template>
    <template v-else-if="name==='DashboardNavbar'"><UDashboardNavbar title="Dashboard"><template #right><UButton icon="i-lucide-plus" @click="action('Dashboard add')"/></template></UDashboardNavbar></template>
    <template v-else-if="name==='DashboardPanel'"><div class="h-64 border border-default rounded-lg overflow-hidden"><UDashboardGroup><UDashboardPanel><UDashboardNavbar title="Panel"/><div class="p-4">Dashboard panel body</div></UDashboardPanel></UDashboardGroup></div></template>
    <template v-else-if="name==='DashboardResizeHandle'"><div class="h-56 border border-default rounded-lg overflow-hidden"><UDashboardGroup><UDashboardPanel :default-size="45"><div class="p-4">Left</div></UDashboardPanel><UDashboardResizeHandle/><UDashboardPanel><div class="p-4">Right</div></UDashboardPanel></UDashboardGroup></div></template>
    <template v-else-if="name==='DashboardSearch'"><UDashboardSearch :groups="commandGroups"/></template>
    <template v-else-if="name==='DashboardSearchButton'"><UDashboardSearchButton label="Search components"/></template>
    <template v-else-if="name==='DashboardSidebar'"><div class="h-72 border border-default rounded-lg overflow-hidden"><UDashboardGroup><UDashboardSidebar><UNavigationMenu orientation="vertical" :items="nav"/></UDashboardSidebar><UDashboardPanel><div class="p-4">Content</div></UDashboardPanel></UDashboardGroup></div></template>
    <template v-else-if="name==='DashboardSidebarCollapse'"><div class="flex items-center gap-3"><UDashboardSidebarCollapse/><span class="text-sm text-muted">Collapse desktop sidebar</span></div></template>
    <template v-else-if="name==='DashboardSidebarToggle'"><div class="flex items-center gap-3"><UDashboardSidebarToggle/><span class="text-sm text-muted">Toggle mobile sidebar</span></div></template>
    <template v-else-if="name==='DashboardToolbar'"><UDashboardToolbar><UButton color="neutral" variant="ghost" @click="action('Filter toggled')">Filter</UButton><UButton color="neutral" variant="ghost" @click="action('Dashboard refreshed')">Refresh</UButton></UDashboardToolbar></template>

    <!-- AI Chat -->
    <template v-else-if="name==='ChatMessage'"><UChatMessage id="lab-demo" role="assistant" :parts="[{ type: 'text', text: 'FastAPI supplied this chat example.' }]"/></template>
    <template v-else-if="name==='ChatMessages'"><UChatMessages :messages="data.messages || []"/></template>
    <template v-else-if="name==='ChatPalette'"><UChatPalette><AsyncPromptSample/></UChatPalette></template>
    <template v-else-if="name==='ChatPrompt'"><AsyncPromptSample/></template>
    <template v-else-if="name==='ChatPromptSubmit'"><AsyncPromptSample/></template>
    <template v-else-if="name==='ChatReasoning'"><UChatReasoning :text="reasoningText" :duration="4"/></template>
    <template v-else-if="name==='ChatShimmer'"><UChatShimmer text="Generating response..." /></template>
    <template v-else-if="name==='ChatTool'"><UChatTool :tool-invocation="toolInvocation"/></template>

    <!-- Editor -->
    <template v-else-if="name==='Editor'"><UEditor v-model="editorValue" content-type="html" placeholder="Start writing..." class="min-h-48 border border-default rounded-lg p-3"/></template>
    <template v-else-if="name==='EditorToolbar'"><div class="space-y-3"><UEditor v-slot="{ editor }" v-model="editorValue" content-type="html" class="min-h-40 border border-default rounded-lg p-3"><UEditorToolbar :editor="editor" :items="[{kind:'mark',mark:'bold',icon:'i-lucide-bold'}]"/></UEditor></div></template>
    <template v-else-if="name==='EditorDragHandle'"><UEditor v-slot="{ editor }" v-model="editorValue" content-type="html" class="min-h-40 border border-default rounded-lg p-3"><UEditorDragHandle :editor="editor"/></UEditor></template>
    <template v-else-if="name==='EditorEmojiMenu'"><UEditor v-model="editorValue" content-type="html" class="min-h-40 border border-default rounded-lg p-3"><UEditorEmojiMenu/></UEditor><p class="text-sm text-muted">Type <UKbd>:</UKbd> in the editor.</p></template>
    <template v-else-if="name==='EditorMentionMenu'"><UEditor v-model="editorValue" content-type="html" class="min-h-40 border border-default rounded-lg p-3"><UEditorMentionMenu :items="data.users || []"/></UEditor><p class="text-sm text-muted">Type <UKbd>@</UKbd> in the editor.</p></template>
    <template v-else-if="name==='EditorSuggestionMenu'"><UEditor v-model="editorValue" content-type="html" class="min-h-40 border border-default rounded-lg p-3"><UEditorSuggestionMenu/></UEditor><p class="text-sm text-muted">Type <UKbd>/</UKbd> in the editor.</p></template>

    <!-- Content: rendered with representative data so the components are visible even without Nuxt Content routing -->
    <template v-else-if="name==='ContentNavigation'"><UContentNavigation :navigation="[{title:'Guide',path:'/guide',children:[{title:'Installation',path:'/guide/install'},{title:'Components',path:'/guide/components'}]}]"/></template>
    <template v-else-if="name==='ContentSearch'"><UContentSearch :files="[{id:'1',title:'Components',titles:['Components'],content:'Nuxt UI components',level:1}]"/></template>
    <template v-else-if="name==='ContentSearchButton'"><UContentSearchButton label="Search documentation"/></template>
    <template v-else-if="name==='ContentSurround'"><UContentSurround :surround="[{title:'Previous component',path:'#previous'},{title:'Next component',path:'#next'}]"/></template>
    <template v-else-if="name==='ContentToc'"><UContentToc :links="[{id:'overview',text:'Overview',depth:2},{id:'api',text:'API',depth:2}]"/></template>

    <!-- Color mode/i18n -->
    <template v-else-if="name==='ColorModeAvatar'"><UColorModeAvatar light="https://i.pravatar.cc/96?img=47" dark="https://i.pravatar.cc/96?img=48" alt="Color mode avatar" size="xl"/></template>
    <template v-else-if="name==='ColorModeButton'"><UColorModeButton/></template>
    <template v-else-if="name==='ColorModeImage'"><UColorModeImage light="https://picsum.photos/seed/light/480/180" dark="https://picsum.photos/seed/dark/480/180" alt="Color mode image" class="rounded-lg"/></template>
    <template v-else-if="name==='ColorModeSelect'"><UColorModeSelect/></template>
    <template v-else-if="name==='ColorModeSwitch'"><UColorModeSwitch/></template>
    <template v-else-if="name==='LocaleSelect'"><ULocaleSelect v-model="locale" :locales="[en, de]"/><p class="text-sm text-muted mt-2">Selected locale: {{locale}}</p></template>

    <template v-else><UAlert color="warning" title="Demo not mapped" :description="`No renderer has been defined for ${name}.`"/></template>
    </template>
  </div>
</template>
