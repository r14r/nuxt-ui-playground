<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "defaultValue": ["1","2","3"]
})
</script>

<template>
  <UPinInput v-bind="demoProps" />
</template>
