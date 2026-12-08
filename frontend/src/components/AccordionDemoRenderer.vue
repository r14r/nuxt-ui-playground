<script setup lang="ts">
import { computed, onBeforeUnmount, onMounted, ref, shallowRef, useTemplateRef } from 'vue'
import type { AccordionItem } from '@nuxt/ui'
import { useSortable } from '@vueuse/integrations/useSortable'
import MarkdownText from './MarkdownText.vue'

const props = defineProps<{ demo?: string }>()

const basicItems: AccordionItem[] = [
  {
    label: 'Icons',
    icon: 'i-lucide-smile',
    content: 'You have nothing to do, @nuxt/icon will handle it automatically.'
  },
  {
    label: 'Colors',
    icon: 'i-lucide-swatch-book',
    content: 'Choose a primary and a neutral color from your Tailwind CSS theme.'
  },
  {
    label: 'Components',
    icon: 'i-lucide-box',
    content: 'You can customize components by using the `class` / `ui` props or in your app.config.ts.'
  }
]

const usageItems: AccordionItem[] = [
  {
    label: 'Is Nuxt UI free to use?',
    content: 'Yes! Nuxt UI is completely free and open source under the MIT license. All components are available to everyone.'
  },
  {
    label: 'Can I use Nuxt UI with Vue without Nuxt?',
    content: 'Yes! Nuxt UI works with standalone Vue projects via its Vite plugin.'
  },
  {
    label: 'Is Nuxt UI production-ready?',
    content: 'Yes! Nuxt UI is used in production with extensive tests, regular updates and active maintenance.'
  }
]

const disabledItems: AccordionItem[] = [
  basicItems[0]!,
  { ...basicItems[1]!, disabled: true },
  basicItems[2]!
]

const trailingItems: AccordionItem[] = [
  { ...basicItems[0]!, trailingIcon: 'i-lucide-plus' },
  basicItems[1]!,
  basicItems[2]!
]

const slotItems: AccordionItem[] = [
  { label: 'Icons', icon: 'i-lucide-smile' },
  { label: 'Colors', icon: 'i-lucide-swatch-book' },
  { label: 'Components', icon: 'i-lucide-box' }
]

const customSlotItems = [
  basicItems[0]!,
  { ...basicItems[1]!, slot: 'colors' as const },
  basicItems[2]!
] satisfies AccordionItem[]

const markdownItems = [
  {
    label: 'Is Nuxt UI free to use?',
    icon: 'i-lucide-circle-help',
    content: 'Yes! Nuxt UI is completely free and open source under the MIT license.'
  },
  {
    label: 'Can I use Nuxt UI with Vue without Nuxt?',
    icon: 'i-lucide-circle-help',
    content: 'Yes! You can follow the [installation guide](https://ui.nuxt.com/docs/getting-started/installation/vue) to get started.'
  },
  {
    label: 'How does Nuxt UI handle accessibility?',
    icon: 'i-lucide-circle-help',
    content: 'Through Reka UI integration, Nuxt UI provides **ARIA attributes**, **keyboard navigation**, **focus management**, and **screen reader support**.'
  }
]

const active = ref('0')
let activeTimer: ReturnType<typeof setInterval> | undefined
onMounted(() => {
  if (props.demo === 'model-value') {
    activeTimer = setInterval(() => {
      active.value = String((Number(active.value) + 1) % basicItems.length)
    }, 2000)
  }
})
onBeforeUnmount(() => {
  if (activeTimer) clearInterval(activeTimer)
})

// Matches the official Nuxt UI example: a shallow-ref item list is passed to
// useSortable together with the actual UAccordion root element.
const sortableItems = shallowRef<AccordionItem[]>(basicItems.map(item => ({ ...item })))
const accordion = useTemplateRef<HTMLElement>('accordion')
useSortable(accordion, sortableItems, { animation: 150 })

const demo = computed(() => props.demo || 'usage')
</script>

<template>
  <div class="w-full max-w-3xl">
    <UAccordion
      v-if="demo === 'usage'"
      :items="usageItems"
      default-value="0"
      class="px-4 max-w-lg"
      :ui="{ content: 'text-muted' }"
    />

    <UAccordion v-else-if="demo === 'items'" :items="basicItems" class="px-4" />

    <UAccordion v-else-if="demo === 'multiple'" type="multiple" :items="basicItems" class="px-4" />

    <UAccordion
      v-else-if="demo === 'collapsible'"
      :items="basicItems"
      :collapsible="false"
      default-value="0"
      class="px-4"
    />

    <UAccordion
      v-else-if="demo === 'unmount'"
      :items="basicItems"
      :unmount-on-hide="false"
      class="px-4"
    />

    <UAccordion v-else-if="demo === 'disabled'" :items="disabledItems" disabled class="px-4" />

    <UAccordion
      v-else-if="demo === 'trailing-icon'"
      :items="trailingItems"
      trailing-icon="i-lucide-arrow-down"
      class="px-4"
    />

    <UAccordion v-else-if="demo === 'model-value'" v-model="active" :items="basicItems" class="px-4" />

    <div v-else-if="demo === 'drag-and-drop'" class="space-y-3">
      <UAlert
        color="neutral"
        variant="subtle"
        icon="i-lucide-grip-vertical"
        title="Drag the accordion rows to reorder them"
        description="This uses @vueuse/integrations/useSortable and Sortable.js, matching the official Nuxt UI example."
      />
      <UAccordion ref="accordion" :items="sortableItems" />
    </div>

    <UAccordion v-else-if="demo === 'body-slot'" :items="slotItems" class="px-4">
      <template #body="{ item }">
        This is the {{ item.label }} panel.
      </template>
    </UAccordion>

    <UAccordion v-else-if="demo === 'content-slot'" :items="slotItems" class="px-4">
      <template #content="{ item }">
        <p class="pb-3.5 text-sm text-muted">This is the {{ item.label }} panel.</p>
      </template>
    </UAccordion>

    <UAccordion v-else-if="demo === 'custom-slot'" :items="customSlotItems" class="px-4">
      <template #colors="{ item }">
        <p class="pb-3.5 text-sm text-primary">{{ (item as { content?: string }).content }}</p>
      </template>
    </UAccordion>

    <UAccordion
      v-else-if="demo === 'markdown'"
      type="multiple"
      :items="markdownItems"
      :unmount-on-hide="false"
      :default-value="['2']"
      :ui="{ trigger: 'text-base', body: 'text-base text-muted' }"
    >
      <template #body="{ item }">
        <MarkdownText :content="String(item.content || '')" />
      </template>
    </UAccordion>

    <UAccordion v-else :items="basicItems" />
  </div>
</template>
