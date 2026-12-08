<script setup lang="ts">
// @ts-nocheck

import { h } from 'vue'

import { reactive } from 'vue'
const demoProps = reactive({
  "resizable": true,
  "collapsible": true,
  "minSize": 22,
  "defaultSize": 35,
  "maxSize": 40,
  "collapsedSize": 0,
  "class": "!min-h-96"
})
</script>

<template>
  <UDashboardSidebar v-bind="demoProps">
    <Placeholder class="h-96" />
  </UDashboardSidebar>
</template>
