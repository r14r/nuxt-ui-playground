<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "size": "lg"
})
</script>

<template>
  <USeparator v-bind="demoProps" />
</template>
