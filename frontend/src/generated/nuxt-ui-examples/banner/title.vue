<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "This is a banner with an important message."
})
</script>

<template>
  <UBanner v-bind="demoProps" />
</template>
