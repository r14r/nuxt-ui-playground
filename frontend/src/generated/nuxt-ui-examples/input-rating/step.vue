<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "step": 0.5,
  "defaultValue": 3.5
})
</script>

<template>
  <UInputRating v-bind="demoProps" />
</template>
