<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Heads up!",
  "description": "You can change the primary color in your app config.",
  "avatar.src": "https://github.com/nuxt.png"
})
</script>

<template>
  <UAlert v-bind="demoProps" />
</template>
