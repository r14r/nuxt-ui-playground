<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "loading": true,
  "items": [{"label":"France","icon":"i-lucide-map-pin","value":"FR"},{"label":"Germany","icon":"i-lucide-map-pin","value":"DE"}],
  "class": "w-full"
})
</script>

<template>
  <UListbox v-bind="demoProps" />
</template>
