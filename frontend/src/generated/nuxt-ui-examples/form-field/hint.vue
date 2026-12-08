<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "label": "Email",
  "hint": "Optional"
})
</script>

<template>
  <UFormField v-bind="demoProps">
    <UInput placeholder="Enter your email" />
  </UFormField>
</template>
