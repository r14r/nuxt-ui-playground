<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "color": "primary",
  "alt": "Benjamin Canac"
})
</script>

<template>
  <UAvatar v-bind="demoProps" />
</template>
