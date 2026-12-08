<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "class": "font-bold rounded-full"
})
</script>

<template>
  <UButton v-bind="demoProps">
    Button
  </UButton>
</template>
