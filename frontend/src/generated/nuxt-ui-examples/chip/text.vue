<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "text": 5,
  "size": "3xl"
})
</script>

<template>
  <UChip v-bind="demoProps">
    <UButton icon="i-lucide-mail" color="neutral" variant="subtle" />
  </UChip>
</template>
