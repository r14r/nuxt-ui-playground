<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Theme",
  "description": "Customize Nuxt UI with your own colors, fonts, and more.",
  "icon": "i-lucide-swatch-book",
  "to": "/docs/getting-started/theme/design-system",
  "target": "_blank",
  "class": "w-96"
})
</script>

<template>
  <UPageFeature v-bind="demoProps" />
</template>
