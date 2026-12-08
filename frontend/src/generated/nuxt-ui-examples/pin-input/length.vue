<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "length": 6,
  "placeholder": "○"
})
</script>

<template>
  <UPinInput v-bind="demoProps" />
</template>
