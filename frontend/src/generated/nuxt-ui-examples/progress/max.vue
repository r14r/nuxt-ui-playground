<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": 3,
  "max": 4
})
</script>

<template>
  <UProgress v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
