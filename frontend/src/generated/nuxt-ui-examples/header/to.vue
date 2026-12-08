<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "to": "/docs",
  "class": "w-full"
})
</script>

<template>
  <UHeader v-bind="demoProps" />
</template>
