<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "defaultValue": 5
})
</script>

<template>
  <UInputNumber v-bind="demoProps" />
</template>
