<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "alt": "Benjamin Canac",
  "size": "md"
})
</script>

<template>
  <UAvatar v-bind="demoProps" />
</template>
