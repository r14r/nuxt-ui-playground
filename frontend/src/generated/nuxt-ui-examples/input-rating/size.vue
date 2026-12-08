<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "size": "xl",
  "defaultValue": 4
})
</script>

<template>
  <UInputRating v-bind="demoProps" />
</template>
