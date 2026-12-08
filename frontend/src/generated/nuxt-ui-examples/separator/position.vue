<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "position": "start",
  "label": "Hello World"
})
</script>

<template>
  <USeparator v-bind="demoProps" />
</template>
