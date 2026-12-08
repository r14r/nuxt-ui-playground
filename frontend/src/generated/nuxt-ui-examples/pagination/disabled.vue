<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "page": 5,
  "total": 100,
  "disabled": true
})
</script>

<template>
  <UPagination v-bind="demoProps" @update:page="demoProps.page = $event" />
</template>
