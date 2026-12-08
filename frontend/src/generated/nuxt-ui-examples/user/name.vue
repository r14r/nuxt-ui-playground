<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "name": "John Doe"
})
</script>

<template>
  <UUser v-bind="demoProps" />
</template>
