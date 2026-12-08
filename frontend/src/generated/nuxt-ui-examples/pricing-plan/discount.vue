<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Solo",
  "description": "For bootstrappers and indie hackers.",
  "price": "$249",
  "discount": "$199",
  "class": "w-96"
})
</script>

<template>
  <UPricingPlan v-bind="demoProps" />
</template>
