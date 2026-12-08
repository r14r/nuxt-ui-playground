<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "format": "cmyk",
  "modelValue": "cmyk(100%, 0%, 45.08%, 24.31%)"
})
</script>

<template>
  <UColorPicker v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
