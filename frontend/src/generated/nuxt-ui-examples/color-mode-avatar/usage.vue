<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "light": "https://github.com/vuejs.png",
  "dark": "https://github.com/nuxt.png"
})
</script>

<template>
  <UColorModeAvatar v-bind="demoProps" />
</template>
