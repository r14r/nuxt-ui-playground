<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "variant": "outline",
  "activeVariant": "subtle",
  "defaultValue": true,
  "label": "Bold"
})
</script>

<template>
  <UToggle v-bind="demoProps" />
</template>
