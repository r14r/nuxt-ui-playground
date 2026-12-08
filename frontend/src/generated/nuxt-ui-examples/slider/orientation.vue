<script setup lang="ts">
// @ts-nocheck

import { h } from 'vue'

import { reactive } from 'vue'
const demoProps = reactive({
  "orientation": "vertical",
  "defaultValue": 50,
  "class": "h-48"
})
</script>

<template>
  <USlider v-bind="demoProps" />
</template>
