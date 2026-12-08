<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": {"label":"Todo"},
  "items": [{"label":"Backlog"},{"label":"Todo"},{"label":"In Progress"},{"label":"Done"}],
  "class": "w-48"
})
</script>

<template>
  <USelectMenu v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
