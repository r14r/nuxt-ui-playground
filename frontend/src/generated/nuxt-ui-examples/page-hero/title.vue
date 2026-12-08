<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Ultimate Vue UI library"
})
</script>

<template>
  <UPageHero v-bind="demoProps" />
</template>
