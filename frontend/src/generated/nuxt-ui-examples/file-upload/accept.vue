<script setup lang="ts">
// @ts-nocheck

import { h } from 'vue'

import { reactive } from 'vue'
const demoProps = reactive({
  "accept": "image/*",
  "class": "w-96 min-h-48"
})
</script>

<template>
  <UFileUpload v-bind="demoProps" />
</template>
