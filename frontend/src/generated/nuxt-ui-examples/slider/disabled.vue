<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "disabled": true,
  "defaultValue": 50
})
</script>

<template>
  <USlider v-bind="demoProps" />
</template>
