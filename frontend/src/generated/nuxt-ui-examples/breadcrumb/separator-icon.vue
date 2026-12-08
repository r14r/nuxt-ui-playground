<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "separatorIcon": "i-lucide-arrow-right",
  "items": [{"label":"Docs","icon":"i-lucide-book-open","to":"/docs"},{"label":"Components","icon":"i-lucide-box","to":"/docs/components"},{"label":"Breadcrumb","icon":"i-lucide-link","to":"/docs/components/breadcrumb"}]
})
</script>

<template>
  <UBreadcrumb v-bind="demoProps" />
</template>
