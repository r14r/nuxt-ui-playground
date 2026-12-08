<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "label": "Email",
  "error": "Please enter a valid email address."
})
</script>

<template>
  <UFormField v-bind="demoProps">
    <UInput placeholder="Enter your email" class="w-full" />
  </UFormField>
</template>
