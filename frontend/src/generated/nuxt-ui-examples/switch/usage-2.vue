<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "defaultValue": true
})
</script>

<template>
  <USwitch v-bind="demoProps" />
</template>
