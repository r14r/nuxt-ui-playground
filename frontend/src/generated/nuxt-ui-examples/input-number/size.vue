<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": 5,
  "size": "xl"
})
</script>

<template>
  <UInputNumber v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
