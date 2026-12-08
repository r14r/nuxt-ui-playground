<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "name": "i-lucide-lightbulb",
  "class": "size-5"
})
</script>

<template>
  <UIcon v-bind="demoProps" />
</template>
