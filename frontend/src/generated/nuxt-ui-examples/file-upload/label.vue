<script setup lang="ts">
// @ts-nocheck

import { h } from 'vue'

import { reactive } from 'vue'
const demoProps = reactive({
  "label": "Drop your image here",
  "class": "w-96 min-h-48"
})
</script>

<template>
  <UFileUpload v-bind="demoProps" />
</template>
