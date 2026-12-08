<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "color": "primary",
  "type": "solid"
})
</script>

<template>
  <USeparator v-bind="demoProps" />
</template>
