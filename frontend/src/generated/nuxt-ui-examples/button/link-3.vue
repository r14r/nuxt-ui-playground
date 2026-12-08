<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "active": true,
  "activeClass": "font-bold",
  "inactiveClass": "font-light"
})
</script>

<template>
  <UButton v-bind="demoProps">
    Button
  </UButton>
</template>
