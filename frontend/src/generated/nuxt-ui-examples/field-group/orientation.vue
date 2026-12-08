<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "orientation": "vertical"
})
</script>

<template>
  <UFieldGroup v-bind="demoProps">
    <UButton color="neutral" variant="subtle" label="Submit" />
  <UButton color="neutral" variant="outline" label="Cancel" />
  </UFieldGroup>
</template>
