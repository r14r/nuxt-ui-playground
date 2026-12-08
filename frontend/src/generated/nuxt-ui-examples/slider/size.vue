<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "size": "xl",
  "defaultValue": 50
})
</script>

<template>
  <USlider v-bind="demoProps" />
</template>
