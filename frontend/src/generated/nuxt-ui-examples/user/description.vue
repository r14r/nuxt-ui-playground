<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "name": "John Doe",
  "description": "Software Engineer"
})
</script>

<template>
  <UUser v-bind="demoProps" />
</template>
