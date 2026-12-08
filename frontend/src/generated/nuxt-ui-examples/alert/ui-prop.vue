<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Heads up!",
  "description": "You can change the primary color in your app config.",
  "icon": "i-lucide-rocket",
  "ui": {"icon":"size-11"}
})
</script>

<template>
  <UAlert v-bind="demoProps" />
</template>
