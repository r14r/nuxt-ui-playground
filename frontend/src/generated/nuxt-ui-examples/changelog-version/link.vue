<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Introducing Nuxt UI v3",
  "description": "Nuxt UI v3 is out! After 1500+ commits, this major redesign brings improved accessibility, Tailwind CSS support, and full Vue compatibility.",
  "date": "2025-03-12",
  "image": "https://nuxt.com/assets/blog/nuxt-ui-v3.png",
  "to": "https://nuxt.com/blog/nuxt-ui-v3",
  "target": "_blank",
  "class": "w-full",
  "ui.container": "max-w-lg"
})
</script>

<template>
  <UChangelogVersion v-bind="demoProps" />
</template>
