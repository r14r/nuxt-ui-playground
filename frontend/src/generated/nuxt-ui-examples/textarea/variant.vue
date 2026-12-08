<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "color": "neutral",
  "variant": "subtle",
  "highlight": false,
  "placeholder": "Type something..."
})
</script>

<template>
  <UTextarea v-bind="demoProps" />
</template>
