<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Solo",
  "description": "For bootstrappers and indie hackers.",
  "price": "$249",
  "features": ["One developer","Unlimited projects","Access to GitHub repository","Unlimited patch & minor updates","Lifetime access"],
  "button": {"label":"Buy now"},
  "variant": "subtle",
  "class": "w-96"
})
</script>

<template>
  <UPricingPlan v-bind="demoProps" />
</template>
