<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "type": "number"
})
</script>

<template>
  <UPinInput v-bind="demoProps" />
</template>
