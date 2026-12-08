<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Tailwind CSS",
  "description": "Nuxt UI integrates with latest Tailwind CSS, bringing significant improvements.",
  "icon": "i-simple-icons-tailwindcss",
  "to": "https://tailwindcss.com/blog/tailwindcss-v4",
  "target": "_blank",
  "variant": "soft",
  "class": "w-96"
})
</script>

<template>
  <UPageCard v-bind="demoProps" />
</template>
