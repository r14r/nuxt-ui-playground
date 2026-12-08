<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "orientation": "vertical",
  "items": [{"- label":"Links","type":"label"},{"- label":"GitHub","icon":"i-simple-icons-github","badge":"6k","to":"https://github.com/nuxt/ui","target":"_blank"}],
  "class": "data-[orientation=vertical]:w-48"
})
</script>

<template>
  <UNavigationMenu v-bind="demoProps" />
</template>
