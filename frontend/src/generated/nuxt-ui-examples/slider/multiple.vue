<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": [25,75]
})
</script>

<template>
  <USlider v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
