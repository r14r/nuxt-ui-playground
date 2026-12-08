<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": ["Vue"],
  "color": "neutral",
  "highlight": true
})
</script>

<template>
  <UInputTags v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
