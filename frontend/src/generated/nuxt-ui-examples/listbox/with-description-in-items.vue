<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "items": [{"label":"France","description":"The Hexagon","icon":"i-lucide-map-pin","value":"FR"},{"label":"Germany","description":"The Federal Republic","icon":"i-lucide-map-pin","value":"DE"},{"label":"Italy","description":"The Boot","icon":"i-lucide-map-pin","value":"IT"},{"label":"Spain","description":"The Bull Skin","icon":"i-lucide-map-pin","value":"ES"}],
  "class": "w-full"
})
</script>

<template>
  <UListbox v-bind="demoProps" />
</template>
