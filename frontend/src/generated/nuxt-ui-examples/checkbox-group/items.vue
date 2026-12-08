<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": ["System"],
  "items": ["System","Light","Dark"]
})
</script>

<template>
  <UCheckboxGroup v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
