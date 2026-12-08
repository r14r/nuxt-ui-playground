<script setup lang="ts">
// @ts-nocheck

import { h } from 'vue'

import { reactive } from 'vue'
const demoProps = reactive({
  "position": "inside",
  "layout": "list",
  "multiple": true,
  "label": "Drop your images here",
  "description": "SVG, PNG, JPG or GIF (max. 2MB)",
  "class": "w-96",
  "ui": {"base":"min-h-48"}
})
</script>

<template>
  <UFileUpload v-bind="demoProps" />
</template>
