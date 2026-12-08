<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "links": [{"label":"Documentation","icon":"i-lucide-book-open","to":"/docs/getting-started"},{"label":"Components","icon":"i-lucide-box","to":"/docs/components"},{"label":"Figma Kit","icon":"i-simple-icons-figma","to":"https://go.nuxt.com/figma-ui","target":"_blank"},{"label":"Releases","icon":"i-simple-icons-github","to":"https://github.com/nuxt/ui/releases","target":"_blank"}]
})
</script>

<template>
  <UPageAnchors v-bind="demoProps" />
</template>
