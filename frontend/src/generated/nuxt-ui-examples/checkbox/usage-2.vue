<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "defaultValue": true
})
</script>

<template>
  <UCheckbox v-bind="demoProps" />
</template>
