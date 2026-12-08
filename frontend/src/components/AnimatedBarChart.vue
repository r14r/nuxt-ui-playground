<script setup lang="ts">
import { nextTick, onMounted, ref, watch } from 'vue'
type Bar = { label: string; value: number }
const props = withDefaults(defineProps<{ data: Bar[]; title?: string; replayKey?: string | number }>(), { title: '' })
const ready = ref(false)
async function replay(){ ready.value=false; await nextTick(); requestAnimationFrame(()=>requestAnimationFrame(()=>ready.value=true)) }
onMounted(replay); watch(()=>props.replayKey,replay); watch(()=>props.data,replay,{deep:true})
const max = () => Math.max(1, ...props.data.map(x=>x.value))
</script>
<template>
  <div>
    <div v-if="title" class="mb-4 text-sm font-medium">{{ title }}</div>
    <div class="flex h-56 items-end gap-3 border-b border-default px-2 pb-7 pt-5">
      <div v-for="(bar,index) in data" :key="bar.label" class="flex h-full min-w-0 flex-1 flex-col justify-end text-center">
        <div class="mb-2 text-xs font-medium text-highlighted transition-opacity duration-300" :class="ready?'opacity-100':'opacity-0'">{{ bar.value }}</div>
        <div class="relative flex-1">
          <div class="absolute inset-x-1 bottom-0 rounded-t-md bg-primary/80 chart-bar" :class="{ 'is-ready': ready }" :style="{ height: `${Math.max(4,(bar.value/max())*100)}%`, '--delay': `${index*90}ms` }" />
        </div>
        <div class="mt-2 truncate text-xs text-muted" :title="bar.label">{{ bar.label }}</div>
      </div>
    </div>
  </div>
</template>
<style scoped>
.chart-bar { transform: scaleY(0); transform-origin: bottom; transition: transform .75s cubic-bezier(.22,.61,.36,1) var(--delay); }
.chart-bar.is-ready { transform: scaleY(1); }
@media (prefers-reduced-motion: reduce) { .chart-bar { transition:none; transform:scaleY(1); } }
</style>
