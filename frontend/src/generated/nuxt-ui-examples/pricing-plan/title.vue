<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Solo",
  "class": "w-96"
})
</script>

<template>
  <UPricingPlan v-bind="demoProps" />
</template>
