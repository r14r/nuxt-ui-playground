<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "icon": "i-lucide-heart",
  "defaultValue": 4
})
</script>

<template>
  <UInputRating v-bind="demoProps" />
</template>
