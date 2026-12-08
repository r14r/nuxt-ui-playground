<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "color": "primary",
  "variant": "solid",
  "icon": "i-lucide-arrow-up"
})
</script>

<template>
  <UChatPromptSubmit v-bind="demoProps" />
</template>
