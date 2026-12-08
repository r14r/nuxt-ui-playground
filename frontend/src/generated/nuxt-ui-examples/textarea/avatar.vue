<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "avatar": {"src":"https://github.com/nuxt.png","loading":"lazy"},
  "size": "md",
  "variant": "outline",
  "placeholder": "Search...",
  "rows": 1
})
</script>

<template>
  <UTextarea v-bind="demoProps" />
</template>
