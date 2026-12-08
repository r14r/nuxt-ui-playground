<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "icon": "i-lucide-file",
  "loading": true,
  "loadingIcon": "i-lucide-loader",
  "title": "Loading projects",
  "description": "Please wait while we fetch your projects."
})
</script>

<template>
  <UEmpty v-bind="demoProps" />
</template>
