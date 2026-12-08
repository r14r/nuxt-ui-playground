<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "class": "lg:flex"
})
</script>

<template>
  <UDashboardSidebarToggle v-bind="demoProps" />
</template>
