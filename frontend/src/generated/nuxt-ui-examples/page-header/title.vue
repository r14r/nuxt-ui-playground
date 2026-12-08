<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "PageHeader",
  "class": "w-full"
})
</script>

<template>
  <UPageHeader v-bind="demoProps" />
</template>
