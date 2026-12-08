<script setup lang="ts">
// @ts-nocheck

import { h } from 'vue'

import { reactive } from 'vue'
const demoProps = reactive({
  "close": true,
  "closeIcon": "i-lucide-panel-right-close",
  "rail": true,
  "collapsible": "icon",
  "side": "right",
  "title": "Navigation",
  "ui": {"container":"h-full"}
})
</script>

<template>
  <USidebar v-bind="demoProps">
    <Placeholder class="h-full" />
  </USidebar>
</template>
