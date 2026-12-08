<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "loading": true,
  "trailing": false,
  "placeholder": "Search...",
  "rows": 1
})
</script>

<template>
  <UTextarea v-bind="demoProps" />
</template>
