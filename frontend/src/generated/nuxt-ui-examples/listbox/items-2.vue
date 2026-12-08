<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "items": [{"- label":"France","icon":"i-lucide-map-pin","value":"FR"},{"- label":"Brazil","icon":"i-lucide-map-pin","value":"BR"}],
  "class": "w-full"
})
</script>

<template>
  <UListbox v-bind="demoProps" />
</template>
