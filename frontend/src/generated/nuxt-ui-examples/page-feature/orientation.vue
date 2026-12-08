<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "orientation": "vertical",
  "title": "Theme",
  "description": "Customize Nuxt UI with your own colors, fonts, and more.",
  "icon": "i-lucide-swatch-book",
  "class": "w-96"
})
</script>

<template>
  <UPageFeature v-bind="demoProps" />
</template>
