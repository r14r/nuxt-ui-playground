<script setup lang="ts">
// @ts-nocheck

import { h } from 'vue'

import { reactive } from 'vue'
const demoProps = reactive({
  "orientation": "vertical",
  "class": "h-48"
})
</script>

<template>
  <UProgress v-bind="demoProps" />
</template>
