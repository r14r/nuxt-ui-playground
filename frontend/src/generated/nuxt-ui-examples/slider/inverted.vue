<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "inverted": true,
  "defaultValue": 25
})
</script>

<template>
  <USlider v-bind="demoProps" />
</template>
