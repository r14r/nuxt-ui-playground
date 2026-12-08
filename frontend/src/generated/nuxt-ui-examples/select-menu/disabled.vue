<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "disabled": true,
  "placeholder": "Select status",
  "items": ["Backlog","Todo","In Progress","Done"],
  "class": "w-48"
})
</script>

<template>
  <USelectMenu v-bind="demoProps" />
</template>
