<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": 50,
  "status": true
})
</script>

<template>
  <UProgress v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
