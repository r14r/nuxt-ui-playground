<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "disabled": true,
  "defaultValue": 3
})
</script>

<template>
  <UInputRating v-bind="demoProps" />
</template>
