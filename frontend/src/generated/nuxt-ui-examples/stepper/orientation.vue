<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "orientation": "vertical",
  "items": [{"title":"Address","description":"Add your address here","icon":"i-lucide-house"},{"title":"Shipping","description":"Set your preferred shipping method","icon":"i-lucide-truck"},{"title":"Checkout","description":"Confirm your order"}],
  "class": "w-full"
})
</script>

<template>
  <UStepper v-bind="demoProps" />
</template>
