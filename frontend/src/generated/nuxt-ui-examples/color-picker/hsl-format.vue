<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "format": "hsl",
  "modelValue": "hsl(153, 100%, 37.8%)"
})
</script>

<template>
  <UColorPicker v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
