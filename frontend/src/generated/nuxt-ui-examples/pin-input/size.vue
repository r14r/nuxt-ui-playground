<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "size": "xl",
  "placeholder": "○"
})
</script>

<template>
  <UPinInput v-bind="demoProps" />
</template>
