<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": ""
})
</script>

<template>
  <UInput v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
