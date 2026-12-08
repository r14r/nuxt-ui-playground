<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Beautiful Vue UI components"
})
</script>

<template>
  <UPageSection v-bind="demoProps" />
</template>
