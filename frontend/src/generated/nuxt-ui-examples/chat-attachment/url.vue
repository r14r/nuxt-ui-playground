<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "name": "landscape.jpg",
  "type": "image/jpeg",
  "url": "https://picsum.photos/id/1015/200"
})
</script>

<template>
  <UChatAttachment v-bind="demoProps" />
</template>
