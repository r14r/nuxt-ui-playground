<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "to": "https://nuxtlabs.com/",
  "target": "_blank",
  "title": "NuxtLabs is joining Vercel!",
  "color": "primary"
})
</script>

<template>
  <UBanner v-bind="demoProps" />
</template>
