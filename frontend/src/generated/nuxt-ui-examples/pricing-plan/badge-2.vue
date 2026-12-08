<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Solo",
  "description": "For bootstrappers and indie hackers.",
  "badge": {"label":"Most popular","color":"neutral","variant":"solid"},
  "class": "w-96"
})
</script>

<template>
  <UPricingPlan v-bind="demoProps" />
</template>
