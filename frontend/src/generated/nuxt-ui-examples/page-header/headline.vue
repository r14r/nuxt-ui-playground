<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "PageHeader",
  "description": "A responsive page header with title, description and actions.",
  "headline": "Components",
  "class": "w-full"
})
</script>

<template>
  <UPageHeader v-bind="demoProps" />
</template>
