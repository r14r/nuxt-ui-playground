<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "avatar": {"src":"https://github.com/nuxt.png","loading":"lazy"},
  "size": "md",
  "color": "neutral",
  "variant": "outline"
})
</script>

<template>
  <UBadge v-bind="demoProps">
    Badge
  </UBadge>
</template>
