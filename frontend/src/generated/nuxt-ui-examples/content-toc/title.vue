<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "On this page",
  "class": "w-full",
  "links": null
})
</script>

<template>
  <UContentToc v-bind="demoProps" />
</template>
