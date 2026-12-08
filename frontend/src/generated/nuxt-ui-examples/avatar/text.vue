<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "text": "+1",
  "size": "md"
})
</script>

<template>
  <UAvatar v-bind="demoProps" />
</template>
