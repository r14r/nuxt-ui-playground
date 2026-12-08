<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Introducing Nuxt Icon v1",
  "description": "Discover Nuxt Icon v1 - a modern, versatile, and customizable icon solution for your Nuxt projects.",
  "badge": {"label":"Release","color":"primary","variant":"solid"},
  "class": "w-96"
})
</script>

<template>
  <UBlogPost v-bind="demoProps" />
</template>
