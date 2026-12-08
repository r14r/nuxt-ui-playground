<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "variant": "subtle",
  "class": "lg:flex"
})
</script>

<template>
  <UDashboardSidebarToggle v-bind="demoProps" />
</template>
