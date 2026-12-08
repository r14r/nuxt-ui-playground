<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "light": "https://picsum.photos/id/29/400",
  "dark": "https://picsum.photos/id/46/400",
  "width": 200,
  "height": 200
})
</script>

<template>
  <UColorModeImage v-bind="demoProps" />
</template>
