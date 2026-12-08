<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "orientation": "vertical",
  "defaultValue": 4
})
</script>

<template>
  <UInputRating v-bind="demoProps" />
</template>
