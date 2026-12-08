<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Introducing Nuxt Icon v1",
  "description": "Discover Nuxt Icon v1 - a modern, versatile, and customizable icon solution for your Nuxt projects.",
  "image": "https://nuxt.com/assets/blog/nuxt-icon/cover.png",
  "date": "2024-11-25",
  "authors": [{"name":"Anthony Fu","description":"antfu7","avatar":{"src":"https://github.com/antfu.png","loading":"lazy"},"to":"https://github.com/antfu","target":"_blank"},{"name":"Benjamin Canac","description":"benjamincanac","avatar":{"src":"https://github.com/benjamincanac.png","loading":"lazy"},"to":"https://github.com/benjamincanac","target":"_blank"}],
  "class": "w-96"
})
</script>

<template>
  <UBlogPost v-bind="demoProps" />
</template>
