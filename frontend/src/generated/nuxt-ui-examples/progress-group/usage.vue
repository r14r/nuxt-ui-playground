<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "max": 128,
  "items": [{"label":"System","value":24,"color":"neutral","icon":"i-lucide-cog"},{"label":"Apps","value":8,"color":"error","icon":"i-lucide-app-window"},{"label":"Documents","value":12,"color":"warning","icon":"i-lucide-file"},{"label":"Multimedia","value":42,"color":"success","icon":"i-lucide-film"}],
  "class": "w-96"
})
</script>

<template>
  <UProgressGroup v-bind="demoProps" />
</template>
