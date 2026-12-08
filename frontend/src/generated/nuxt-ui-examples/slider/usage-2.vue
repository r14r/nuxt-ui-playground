<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "defaultValue": 50
})
</script>

<template>
  <USlider v-bind="demoProps" />
</template>
