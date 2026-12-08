<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "size": "xl"
})
</script>

<template>
  <UInputTime v-bind="demoProps" />
</template>
