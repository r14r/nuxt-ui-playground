<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": 5,
  "increment": {"color":"neutral","variant":"solid","size":"xs"},
  "decrement": {"color":"neutral","variant":"solid","size":"xs"}
})
</script>

<template>
  <UInputNumber v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
