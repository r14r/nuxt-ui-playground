<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "loading": true,
  "trailing": false
})
</script>

<template>
  <UButton v-bind="demoProps">
    Button
  </UButton>
</template>
