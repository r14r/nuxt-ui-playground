<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "src": "https://github.com/benjamincanac.png",
  "loading": "lazy"
})
</script>

<template>
  <UAvatar v-bind="demoProps" />
</template>
