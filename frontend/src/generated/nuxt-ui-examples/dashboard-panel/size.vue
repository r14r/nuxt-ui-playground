<script setup lang="ts">
// @ts-nocheck

import { h } from 'vue'

import { reactive } from 'vue'
const demoProps = reactive({
  "resizable": true,
  "minSize": 22,
  "defaultSize": 35,
  "maxSize": 40,
  "class": "!min-h-96"
})
</script>

<template>
  <UDashboardPanel v-bind="demoProps">
    <template #body>
      <Placeholder class="h-96" />
    </template>
  </UDashboardPanel>
</template>
