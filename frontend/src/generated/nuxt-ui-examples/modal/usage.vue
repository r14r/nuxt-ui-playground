<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({

})
</script>

<template>
  <UModal v-bind="demoProps">
    <UButton label="Open" color="neutral" variant="subtle" />
    <template #content>
      <Placeholder class="h-48 m-4" />
    </template>
  </UModal>
</template>
