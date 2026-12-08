<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "variant": "subtle"
})
</script>

<template>
  <UDashboardSidebarCollapse v-bind="demoProps" />
</template>
