<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "avatar.src": "https://github.com/nuxt.png",
  "title": "No projects found",
  "description": "It looks like you haven't added any projects. Create one to get started."
})
</script>

<template>
  <UEmpty v-bind="demoProps" />
</template>
