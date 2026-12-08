<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "indicator": "hidden",
  "orientation": "horizontal",
  "variant": "table",
  "defaultValue": ["System"],
  "items": [{"label":"System","icon":"i-lucide-monitor","value":"System","class":"w-20"},{"label":"Light","icon":"i-lucide-sun","class":"w-20","value":"Light"},{"label":"Dark","icon":"i-lucide-moon","class":"w-20","value":"Dark"}]
})
</script>

<template>
  <UCheckboxGroup v-bind="demoProps" />
</template>
