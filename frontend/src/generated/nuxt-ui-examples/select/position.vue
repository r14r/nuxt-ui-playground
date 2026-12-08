<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": "Todo",
  "content": {"position":"item-aligned"},
  "items": ["Backlog","Todo","In Progress","Done"],
  "class": "w-48"
})
</script>

<template>
  <USelect v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
