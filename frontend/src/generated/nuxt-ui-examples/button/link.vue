<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "to": "https://github.com/nuxt/ui",
  "target": "_blank"
})
</script>

<template>
  <UButton v-bind="demoProps">
    Button
  </UButton>
</template>
