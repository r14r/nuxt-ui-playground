<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "color": "neutral",
  "variant": "subtle",
  "highlight": false,
  "placeholder": "○"
})
</script>

<template>
  <UPinInput v-bind="demoProps" />
</template>
