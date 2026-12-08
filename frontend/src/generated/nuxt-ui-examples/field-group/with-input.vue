<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({

})
</script>

<template>
  <UFieldGroup v-bind="demoProps">
    <UInput color="neutral" variant="outline" placeholder="Enter token" />
  <UButton color="neutral" variant="subtle" icon="i-lucide-clipboard" />
  </UFieldGroup>
</template>
