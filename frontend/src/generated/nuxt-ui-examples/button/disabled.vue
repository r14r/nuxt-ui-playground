<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "disabled": true
})
</script>

<template>
  <UButton v-bind="demoProps">
    Button
  </UButton>
</template>
