<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Dashboard",
  "class": "w-full"
})
</script>

<template>
  <UDashboardNavbar v-bind="demoProps" />
</template>
