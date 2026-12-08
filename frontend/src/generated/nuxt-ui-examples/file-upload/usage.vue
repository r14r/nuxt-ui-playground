<script setup lang="ts">
// @ts-nocheck

import { h } from 'vue'

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": null,
  "class": "w-96 min-h-48"
})
</script>

<template>
  <UFileUpload v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
