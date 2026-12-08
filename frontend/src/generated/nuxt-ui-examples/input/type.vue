<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "type": "file"
})
</script>

<template>
  <UInput v-bind="demoProps" />
</template>
