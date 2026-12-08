<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "No projects found"
})
</script>

<template>
  <UEmpty v-bind="demoProps" />
</template>
