<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "disabled": true,
  "label": "Bold"
})
</script>

<template>
  <UToggle v-bind="demoProps" />
</template>
