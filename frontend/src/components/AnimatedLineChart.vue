<script setup lang="ts">
import { computed, nextTick, onMounted, ref, watch } from 'vue'

type Point = { label: string; value: number }
const props = withDefaults(defineProps<{ data: Point[]; title?: string; height?: number; replayKey?: string | number }>(), { height: 240, title: '' })
const ready = ref(false)
const width = 720
const pad = { left: 48, right: 20, top: 22, bottom: 42 }
const maxValue = computed(() => Math.max(1, ...props.data.map(p => p.value)))
const minValue = computed(() => Math.min(0, ...props.data.map(p => p.value)))
const range = computed(() => Math.max(1, maxValue.value - minValue.value))
const points = computed(() => props.data.map((point, index) => {
  const x = pad.left + (props.data.length <= 1 ? 0 : index * ((width - pad.left - pad.right) / (props.data.length - 1)))
  const y = pad.top + ((maxValue.value - point.value) / range.value) * (props.height - pad.top - pad.bottom)
  return { ...point, x, y }
}))
const path = computed(() => points.value.map((p, i) => `${i ? 'L' : 'M'} ${p.x} ${p.y}`).join(' '))

async function replay() {
  ready.value = false
  await nextTick()
  requestAnimationFrame(() => requestAnimationFrame(() => { ready.value = true }))
}
onMounted(replay)
watch(() => props.replayKey, replay)
watch(() => props.data, replay, { deep: true })
</script>

<template>
  <div class="min-w-0">
    <div v-if="title" class="mb-3 text-sm font-medium">{{ title }}</div>
    <svg class="w-full overflow-visible" :viewBox="`0 0 ${width} ${height}`" role="img" :aria-label="title || 'Animated line chart'">
      <g class="text-muted">
        <line v-for="i in 4" :key="i" :x1="pad.left" :x2="width-pad.right" :y1="pad.top + (i-1)*(height-pad.top-pad.bottom)/3" :y2="pad.top + (i-1)*(height-pad.top-pad.bottom)/3" stroke="currentColor" opacity="0.13" />
      </g>
      <path :d="path" fill="none" stroke="currentColor" class="text-primary chart-line" pathLength="1" :class="{ 'is-ready': ready }" />
      <g v-for="(p,index) in points" :key="p.label" class="chart-point" :class="{ 'is-ready': ready }" :style="{ '--delay': `${360 + index*85}ms` }">
        <circle :cx="p.x" :cy="p.y" r="5" fill="currentColor" class="text-primary" />
        <text :x="p.x" :y="height-14" text-anchor="middle" font-size="12" fill="currentColor" class="text-muted">{{ p.label }}</text>
        <text :x="p.x" :y="p.y-12" text-anchor="middle" font-size="12" fill="currentColor" class="text-highlighted">{{ p.value }}</text>
      </g>
    </svg>
  </div>
</template>

<style scoped>
.chart-line { stroke-width: 4; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 1; stroke-dashoffset: 1; transition: stroke-dashoffset 1.15s cubic-bezier(.22,.61,.36,1); }
.chart-line.is-ready { stroke-dashoffset: 0; }
.chart-point { opacity: 0; transform: translateY(8px); transition: opacity .3s ease var(--delay), transform .3s ease var(--delay); }
.chart-point.is-ready { opacity: 1; transform: translateY(0); }
@media (prefers-reduced-motion: reduce) { .chart-line, .chart-point { transition: none; } .chart-line { stroke-dashoffset: 0; } .chart-point { opacity: 1; transform: none; } }
</style>
