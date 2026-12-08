<script setup lang="ts">
import { ref, useTemplateRef } from 'vue'
const el = useTemplateRef('el')
const size = ref(32)
const { style, isOverflowing } = useScrollShadow(el, { orientation: 'horizontal', size })
</script>
<template><div class="space-y-3"><UFormField :label="`Shadow size: ${size}px`"><USlider v-model="size" :min="0" :max="80" /></UFormField><div ref="el" :style="style" class="flex gap-3 overflow-x-auto max-w-xl p-2"><UCard v-for="i in 12" :key="i" class="min-w-32">Item {{ i }}</UCard></div><UBadge>{{ isOverflowing ? 'Overflow detected' : 'No overflow' }}</UBadge></div></template>
