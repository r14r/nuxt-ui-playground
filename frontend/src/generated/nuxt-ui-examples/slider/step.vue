<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "step": 10,
  "defaultValue": 50
})
</script>

<template>
  <USlider v-bind="demoProps" />
</template>
