<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": {"label":"France","icon":"i-lucide-map-pin","value":"FR"},
  "items": [{"label":"France","icon":"i-lucide-map-pin","value":"FR"},{"label":"Germany","icon":"i-lucide-map-pin","value":"DE"},{"label":"Italy","icon":"i-lucide-map-pin","value":"IT"},{"label":"Spain","icon":"i-lucide-map-pin","value":"ES"},{"label":"Netherlands","icon":"i-lucide-map-pin","value":"NL"},{"label":"Poland","icon":"i-lucide-map-pin","value":"PL"},{"label":"Belgium","icon":"i-lucide-map-pin","value":"BE"},{"label":"Portugal","icon":"i-lucide-map-pin","value":"PT"},{"label":"Austria","icon":"i-lucide-map-pin","value":"AT"},{"label":"Sweden","icon":"i-lucide-map-pin","value":"SE"}],
  "class": "w-full"
})
</script>

<template>
  <UListbox v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
