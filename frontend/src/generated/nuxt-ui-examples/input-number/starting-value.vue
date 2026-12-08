<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "startingValue": 18,
  "placeholder": "Age"
})
</script>

<template>
  <UInputNumber v-bind="demoProps" />
</template>
