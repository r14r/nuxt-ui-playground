<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Solo",
  "description": "For bootstrappers and indie hackers.",
  "price": "$249",
  "features": [{"title":"One developer","icon":"i-lucide-user"},{"title":"Unlimited projects","icon":"i-lucide-infinity"},{"title":"Access to GitHub repository","icon":"i-lucide-github"},{"title":"Unlimited patch & minor updates","icon":"i-lucide-refresh-cw"},{"title":"Lifetime access","icon":"i-lucide-clock"}],
  "class": "w-96"
})
</script>

<template>
  <UPricingPlan v-bind="demoProps" />
</template>
