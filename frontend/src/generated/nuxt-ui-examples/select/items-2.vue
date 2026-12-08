<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": "backlog",
  "items": [{"label":"Backlog","value":"backlog"},{"label":"Todo","value":"todo"},{"label":"In Progress","value":"in_progress"},{"label":"Done","value":"done"}],
  "class": "w-48"
})
</script>

<template>
  <USelect v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
