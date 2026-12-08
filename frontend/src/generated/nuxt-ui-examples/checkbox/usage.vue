<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": true
})
</script>

<template>
  <UCheckbox v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
