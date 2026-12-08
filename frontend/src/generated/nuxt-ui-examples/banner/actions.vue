<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "This is a banner with actions.",
  "actions": [{"label":"Action 1","variant":"outline"},{"label":"Action 2","trailingIcon":"i-lucide-arrow-right"}]
})
</script>

<template>
  <UBanner v-bind="demoProps" />
</template>
