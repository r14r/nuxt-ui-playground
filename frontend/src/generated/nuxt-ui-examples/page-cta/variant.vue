<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Trusted and supported by our amazing community",
  "description": "We've built a strong, lasting partnership. Their trust is our driving force, propelling us towards shared success.",
  "variant": "soft",
  "links": [{"label":"Get started","color":"neutral"},{"label":"Learn more","color":"neutral","variant":"subtle","trailingIcon":"i-lucide-arrow-right"}]
})
</script>

<template>
  <UPageCTA v-bind="demoProps" />
</template>
