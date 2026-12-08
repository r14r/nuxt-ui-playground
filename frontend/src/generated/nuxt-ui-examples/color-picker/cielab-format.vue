<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "format": "lab",
  "modelValue": "lab(68.88% -60.41% 32.55%)"
})
</script>

<template>
  <UColorPicker v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
