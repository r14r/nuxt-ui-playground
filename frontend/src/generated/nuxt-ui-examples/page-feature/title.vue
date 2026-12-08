<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Theme",
  "class": "w-96"
})
</script>

<template>
  <UPageFeature v-bind="demoProps" />
</template>
