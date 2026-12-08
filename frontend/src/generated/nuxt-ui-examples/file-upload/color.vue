<script setup lang="ts">
// @ts-nocheck

import { h } from 'vue'

import { reactive } from 'vue'
const demoProps = reactive({
  "color": "neutral",
  "highlight": true,
  "label": "Drop your image here",
  "description": "SVG, PNG, JPG or GIF (max. 2MB)",
  "class": "w-96 min-h-48"
})
</script>

<template>
  <UFileUpload v-bind="demoProps" />
</template>
