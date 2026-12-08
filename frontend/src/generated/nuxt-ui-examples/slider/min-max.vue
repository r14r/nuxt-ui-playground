<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "min": 0,
  "max": 50,
  "defaultValue": 50
})
</script>

<template>
  <USlider v-bind="demoProps" />
</template>
