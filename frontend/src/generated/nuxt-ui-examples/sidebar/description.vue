<script setup lang="ts">
// @ts-nocheck

import { h } from 'vue'

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Navigation",
  "description": "Browse your workspace",
  "ui": {"container":"h-full"}
})
</script>

<template>
  <USidebar v-bind="demoProps">
    <Placeholder class="h-full" />
  </USidebar>
</template>
