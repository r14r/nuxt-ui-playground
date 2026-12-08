<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Beautiful Vue UI components",
  "description": "Nuxt UI provides a comprehensive suite of components and utilities to help you build beautiful and accessible web applications with Vue and Nuxt.",
  "links": [{"label":"Get started","to":"/docs/getting-started","icon":"i-lucide-square-play","color":"neutral"},{"label":"Explore components","to":"/docs/components/app","color":"neutral","variant":"subtle","trailingIcon":"i-lucide-arrow-right"}]
})
</script>

<template>
  <UPageSection v-bind="demoProps" />
</template>
