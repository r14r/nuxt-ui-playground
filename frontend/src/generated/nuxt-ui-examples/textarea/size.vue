<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "size": "xl",
  "placeholder": "Type something..."
})
</script>

<template>
  <UTextarea v-bind="demoProps" />
</template>
