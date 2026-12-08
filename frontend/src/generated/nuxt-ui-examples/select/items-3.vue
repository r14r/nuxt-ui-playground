<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": "Apple",
  "items": ["- Apple"]
})
</script>

<template>
  <USelect v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
