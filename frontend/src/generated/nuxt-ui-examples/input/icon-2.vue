<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "trailingIcon": "i-lucide-at-sign",
  "placeholder": "Enter your email",
  "size": "md"
})
</script>

<template>
  <UInput v-bind="demoProps" />
</template>
