<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "size": "xl",
  "variant": "area",
  "label": "Drop your image here",
  "description": "SVG, PNG, JPG or GIF (max. 2MB)"
})
</script>

<template>
  <UFileUpload v-bind="demoProps" />
</template>
