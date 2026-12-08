<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": 5,
  "variant": "subtle",
  "color": "neutral",
  "highlight": false
})
</script>

<template>
  <UInputNumber v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
