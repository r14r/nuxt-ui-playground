<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "color": "neutral",
  "variant": "link",
  "highlight": false,
  "items": [{"- label":"Guide","icon":"i-lucide-book-open","to":"/docs/getting-started"},{"- label":"GitHub","icon":"i-simple-icons-github","badge":"6k","to":"https://github.com/nuxt/ui","target":"_blank"}],
  "class": "w-full"
})
</script>

<template>
  <UNavigationMenu v-bind="demoProps" />
</template>
