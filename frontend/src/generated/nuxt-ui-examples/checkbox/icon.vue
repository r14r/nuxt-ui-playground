<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "icon": "i-lucide-heart",
  "defaultValue": true,
  "label": "Check me"
})
</script>

<template>
  <UCheckbox v-bind="demoProps" />
</template>
