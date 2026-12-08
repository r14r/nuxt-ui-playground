<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "class": "w-full"
})
</script>

<template>
  <UHeader v-bind="demoProps">
    <template #title>
      <Logo class="h-6 w-auto" />
    </template>
  </UHeader>
</template>
