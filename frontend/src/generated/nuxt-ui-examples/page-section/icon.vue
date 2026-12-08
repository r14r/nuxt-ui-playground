<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Beautiful Vue UI components",
  "description": "Nuxt UI provides a comprehensive suite of components and utilities to help you build beautiful and accessible web applications with Vue and Nuxt.",
  "icon": "i-lucide-rocket"
})
</script>

<template>
  <UPageSection v-bind="demoProps" />
</template>
