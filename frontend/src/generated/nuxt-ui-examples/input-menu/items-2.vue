<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": {"label":"Todo"},
  "items": [{"label":"Backlog"},{"label":"Todo"},{"label":"In Progress"},{"label":"Done"}]
})
</script>

<template>
  <UInputMenu v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
