<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "chevron": "leading",
  "icon": "i-lucide-brain",
  "text": "The user is asking about Vue components...",
  "class": "w-60"
})
</script>

<template>
  <UChatReasoning v-bind="demoProps" />
</template>
