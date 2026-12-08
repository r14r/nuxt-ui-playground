<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "length": 10,
  "step": 0.5,
  "defaultValue": 7.5
})
</script>

<template>
  <UInputRating v-bind="demoProps" />
</template>
