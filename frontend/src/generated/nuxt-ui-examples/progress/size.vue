<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "size": "xl"
})
</script>

<template>
  <UProgress v-bind="demoProps" />
</template>
