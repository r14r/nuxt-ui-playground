<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Tailwind CSS",
  "description": "Nuxt UI integrates with latest Tailwind CSS, bringing significant improvements.",
  "icon": "i-simple-icons-tailwindcss",
  "orientation": "horizontal",
  "highlight": true,
  "highlightColor": "primary"
})
</script>

<template>
  <UPageCard v-bind="demoProps">
    <img src="/tailwindcss-v4.svg" alt="Tailwind CSS" class="w-full" />
  </UPageCard>
</template>
