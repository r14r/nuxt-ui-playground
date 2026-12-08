<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Solo",
  "description": "For bootstrappers and indie hackers.",
  "price": "$249",
  "features": ["One developer","Unlimited projects","Access to GitHub repository","Lifetime access"],
  "button": {"label":"Buy now"},
  "orientation": "horizontal",
  "variant": "outline",
  "class": "w-full"
})
</script>

<template>
  <UPricingPlan v-bind="demoProps" />
</template>
