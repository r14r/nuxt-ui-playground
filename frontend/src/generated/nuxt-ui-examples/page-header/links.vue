<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "PageHeader",
  "description": "A responsive page header with title, description and actions.",
  "headline": "Components",
  "links": [{"label":"GitHub","icon":"i-simple-icons-github","to":"https://github.com/nuxt/ui/tree/v4/src/runtime/components/PageHeader.vue","target":"_blank"}],
  "class": "w-full"
})
</script>

<template>
  <UPageHeader v-bind="demoProps" />
</template>
