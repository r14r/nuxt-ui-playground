<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Tailwind CSS",
  "description": "Nuxt UI integrates with latest Tailwind CSS, bringing significant improvements.",
  "class": "w-96"
})
</script>

<template>
  <UPageCard v-bind="demoProps" />
</template>
