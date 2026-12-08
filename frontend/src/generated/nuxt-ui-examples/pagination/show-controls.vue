<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "page": 5,
  "showControls": false,
  "showEdges": true,
  "total": 100
})
</script>

<template>
  <UPagination v-bind="demoProps" @update:page="demoProps.page = $event" />
</template>
