<script setup lang="ts">
import { nextTick, onMounted, ref, watch } from 'vue'
const props=withDefaults(defineProps<{ nodes?: string[]; replayKey?: string|number }>(),{nodes:()=>['Objective','Planner','Executor','Reviewer','Result']})
const ready=ref(false)
async function replay(){ready.value=false;await nextTick();requestAnimationFrame(()=>requestAnimationFrame(()=>ready.value=true))}
onMounted(replay);watch(()=>props.replayKey,replay)
</script>
<template>
  <div class="overflow-x-auto py-4">
    <div class="flex min-w-[680px] items-center justify-between gap-2">
      <template v-for="(node,index) in nodes" :key="node">
        <div class="flow-node flex min-h-20 min-w-28 items-center justify-center rounded-xl border border-default bg-elevated px-4 text-center text-sm font-medium shadow-sm" :class="{'is-ready':ready}" :style="{'--delay':`${index*150}ms`}">{{node}}</div>
        <div v-if="index<nodes.length-1" class="relative h-0.5 flex-1 overflow-visible bg-default">
          <div class="flow-line absolute inset-0 bg-primary" :class="{'is-ready':ready}" :style="{'--delay':`${index*150+90}ms`}" />
          <UIcon name="i-lucide-chevron-right" class="flow-arrow absolute -right-2 -top-2.5 size-5 text-primary" :class="{'is-ready':ready}" :style="{'--delay':`${index*150+450}ms`}" />
        </div>
      </template>
    </div>
  </div>
</template>
<style scoped>
.flow-node{opacity:0;transform:translateY(10px) scale(.97);transition:opacity .32s ease var(--delay),transform .32s ease var(--delay)}
.flow-node.is-ready{opacity:1;transform:none}.flow-line{transform:scaleX(0);transform-origin:left;transition:transform .55s ease var(--delay)}.flow-line.is-ready{transform:scaleX(1)}.flow-arrow{opacity:0;transform:translateX(-8px);transition:opacity .2s ease var(--delay),transform .2s ease var(--delay)}.flow-arrow.is-ready{opacity:1;transform:none}
@media(prefers-reduced-motion:reduce){.flow-node,.flow-line,.flow-arrow{transition:none;opacity:1;transform:none}}
</style>
