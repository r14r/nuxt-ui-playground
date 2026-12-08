<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "label": "Check me"
})
</script>

<template>
  <UCheckbox v-bind="demoProps" />
</template>
