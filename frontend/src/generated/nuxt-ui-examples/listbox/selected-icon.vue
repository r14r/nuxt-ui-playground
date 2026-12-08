<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": "FR",
  "selectedIcon": "i-lucide-flame",
  "valueKey": "value",
  "items": [{"label":"France","icon":"i-lucide-map-pin","value":"FR"},{"label":"Germany","icon":"i-lucide-map-pin","value":"DE"},{"label":"Italy","icon":"i-lucide-map-pin","value":"IT"},{"label":"Spain","icon":"i-lucide-map-pin","value":"ES"}],
  "class": "w-full"
})
</script>

<template>
  <UListbox v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
