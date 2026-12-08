<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "length": 7,
  "separator": [3,4],
  "placeholder": "○"
})
</script>

<template>
  <UPinInput v-bind="demoProps" />
</template>
