<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Introducing Nuxt UI v3",
  "class": "w-full",
  "ui.container": "max-w-lg"
})
</script>

<template>
  <UChangelogVersion v-bind="demoProps" />
</template>
