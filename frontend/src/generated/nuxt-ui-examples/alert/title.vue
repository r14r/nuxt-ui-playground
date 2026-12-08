<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Heads up!"
})
</script>

<template>
  <UAlert v-bind="demoProps" />
</template>
