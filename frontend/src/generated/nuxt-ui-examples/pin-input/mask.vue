<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "mask": true,
  "defaultValue": ["1","2","3","4","5"]
})
</script>

<template>
  <UPinInput v-bind="demoProps" />
</template>
