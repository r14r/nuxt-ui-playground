<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": "todo",
  "valueKey": "id",
  "items": [{"label":"Backlog","id":"backlog"},{"label":"Todo","id":"todo"},{"label":"In Progress","id":"in_progress"},{"label":"Done","id":"done"}],
  "class": "w-48"
})
</script>

<template>
  <USelectMenu v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
