<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Ultimate Vue UI library",
  "description": "A Nuxt/Vue-integrated UI library providing a rich set of fully-styled, accessible and highly customizable components for building modern web applications.",
  "links": [{"label":"Get started","to":"/docs/getting-started","icon":"i-lucide-square-play"},{"label":"Learn more","to":"/docs/getting-started/theme/design-system","color":"neutral","variant":"subtle","trailingIcon":"i-lucide-arrow-right"}]
})
</script>

<template>
  <UPageHero v-bind="demoProps" />
</template>
