<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "placeholder": "Enter a number"
})
</script>

<template>
  <UInputNumber v-bind="demoProps" />
</template>
