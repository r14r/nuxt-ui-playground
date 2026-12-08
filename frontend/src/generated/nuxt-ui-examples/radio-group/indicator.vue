<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "indicator": "hidden",
  "orientation": "horizontal",
  "variant": "table",
  "defaultValue": "System",
  "items": [{"label":"System","icon":"i-lucide-monitor","value":"System","class":"w-20"},{"label":"Light","icon":"i-lucide-sun","value":"Light","class":"w-20"},{"label":"Dark","icon":"i-lucide-moon","value":"Dark","class":"w-20"}]
})
</script>

<template>
  <URadioGroup v-bind="demoProps" />
</template>
