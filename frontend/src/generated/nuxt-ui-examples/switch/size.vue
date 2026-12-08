<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "size": "xl",
  "defaultValue": true,
  "label": "Check me"
})
</script>

<template>
  <USwitch v-bind="demoProps" />
</template>
