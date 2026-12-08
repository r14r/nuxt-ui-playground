<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": "Apple",
  "items": [{"- type":"label","label":"Fruits"},{"- type":"label","label":"Vegetables"}]
})
</script>

<template>
  <UInputMenu v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
