<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "class": "w-full"
})
</script>

<template>
  <UHeader v-bind="demoProps">
    <template #left>
      <NuxtLink to="/docs">
  <Logo class="h-6 w-auto" />
  </NuxtLink>
    </template>
  </UHeader>
</template>
