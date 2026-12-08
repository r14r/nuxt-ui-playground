<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "filter": {"placeholder":"Filter...","icon":"i-lucide-search"},
  "items": [{"label":"France","icon":"i-lucide-map-pin","value":"FR"},{"label":"Germany","icon":"i-lucide-map-pin","value":"DE"},{"label":"Italy","icon":"i-lucide-map-pin","value":"IT"},{"label":"Spain","icon":"i-lucide-map-pin","value":"ES"},{"label":"Netherlands","icon":"i-lucide-map-pin","value":"NL"},{"label":"Poland","icon":"i-lucide-map-pin","value":"PL"}],
  "class": "w-full"
})
</script>

<template>
  <UListbox v-bind="demoProps" />
</template>
