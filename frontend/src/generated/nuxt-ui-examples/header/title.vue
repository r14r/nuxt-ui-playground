<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Nuxt UI",
  "class": "w-full"
})
</script>

<template>
  <UHeader v-bind="demoProps" />
</template>
