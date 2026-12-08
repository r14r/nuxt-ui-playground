<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "icon": "i-lucide-rocket",
  "color": "neutral",
  "variant": "outline",
  "ui": {"leadingIcon":"text-primary"}
})
</script>

<template>
  <UButton v-bind="demoProps">
    Button
  </UButton>
</template>
