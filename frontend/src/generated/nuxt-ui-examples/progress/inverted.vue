<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "inverted": true,
  "modelValue": 25
})
</script>

<template>
  <UProgress v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
