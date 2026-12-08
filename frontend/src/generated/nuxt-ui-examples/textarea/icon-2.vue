<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "trailingIcon": "i-lucide-at-sign",
  "placeholder": "Enter your email",
  "size": "md",
  "rows": 1
})
</script>

<template>
  <UTextarea v-bind="demoProps" />
</template>
