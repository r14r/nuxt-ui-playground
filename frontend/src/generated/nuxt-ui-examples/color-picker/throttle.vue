<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "throttle": 100,
  "modelValue": "#00C16A"
})
</script>

<template>
  <UColorPicker v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
