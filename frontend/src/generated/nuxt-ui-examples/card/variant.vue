<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "variant": "subtle",
  "class": "w-full"
})
</script>

<template>
  <UCard v-bind="demoProps">
    <template #header>
      <Placeholder class="h-8" />
    </template>
    <Placeholder class="h-32" />
    <template #footer>
      <Placeholder class="h-8" />
    </template>
  </UCard>
</template>
