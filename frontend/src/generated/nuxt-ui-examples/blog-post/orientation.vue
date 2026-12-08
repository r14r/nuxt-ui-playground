<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Introducing Nuxt Icon v1",
  "description": "Discover Nuxt Icon v1 - a modern, versatile, and customizable icon solution for your Nuxt projects.",
  "image": "https://nuxt.com/assets/blog/nuxt-icon/cover.png",
  "date": "2024-11-25",
  "to": "https://nuxt.com/blog/nuxt-icon-v1-0",
  "target": "_blank",
  "orientation": "horizontal",
  "variant": "outline"
})
</script>

<template>
  <UBlogPost v-bind="demoProps" />
</template>
