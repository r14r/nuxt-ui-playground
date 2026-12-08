<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "icon": "i-lucide-image",
  "size": "md"
})
</script>

<template>
  <UAvatar v-bind="demoProps" />
</template>
