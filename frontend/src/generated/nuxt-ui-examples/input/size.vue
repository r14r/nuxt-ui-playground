<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "size": "xl",
  "placeholder": "Search..."
})
</script>

<template>
  <UInput v-bind="demoProps" />
</template>
