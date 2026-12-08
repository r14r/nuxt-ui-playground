<script setup lang="ts">
// @ts-nocheck

import { h } from 'vue'

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": "",
  "placeholder": "Start writing...",
  "class": "w-full min-h-7"
})
</script>

<template>
  <UEditor v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
