<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Ultimate Vue UI library",
  "description": "A Nuxt/Vue-integrated UI library providing a rich set of fully-styled, accessible and highly customizable components for building modern web applications.",
  "headline": "New release"
})
</script>

<template>
  <UPageHero v-bind="demoProps" />
</template>
