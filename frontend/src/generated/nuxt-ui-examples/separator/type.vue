<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "type": "dashed"
})
</script>

<template>
  <USeparator v-bind="demoProps" />
</template>
