<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "format": "rgb",
  "modelValue": "rgb(0, 193, 106)"
})
</script>

<template>
  <UColorPicker v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
