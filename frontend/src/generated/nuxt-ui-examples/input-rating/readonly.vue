<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "readonly": true,
  "defaultValue": 4.5
})
</script>

<template>
  <UInputRating v-bind="demoProps" />
</template>
