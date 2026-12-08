<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "size": "xl"
})
</script>

<template>
  <UFieldGroup v-bind="demoProps">
    <UButton color="neutral" variant="subtle" label="Button" />
  <UButton color="neutral" variant="outline" icon="i-lucide-chevron-down" />
  </UFieldGroup>
</template>
