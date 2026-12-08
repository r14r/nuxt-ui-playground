<script setup lang="ts">
// @ts-nocheck

import { h } from 'vue'

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": "<h1>Hello World</h1>\n<p>This is a <strong>rich text</strong> editor.</p>",
  "contentType": "html",
  "class": "w-full min-h-21"
})
</script>

<template>
  <UEditor v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
