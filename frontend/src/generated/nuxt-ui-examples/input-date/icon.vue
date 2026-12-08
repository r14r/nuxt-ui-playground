<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "icon": "i-lucide-calendar"
})
</script>

<template>
  <UInputDate v-bind="demoProps" />
</template>
