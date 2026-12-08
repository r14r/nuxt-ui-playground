<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Introducing Nuxt Icon v1",
  "class": "w-96"
})
</script>

<template>
  <UBlogPost v-bind="demoProps" />
</template>
