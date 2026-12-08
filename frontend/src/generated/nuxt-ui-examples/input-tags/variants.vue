<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": ["Vue"],
  "variant": "subtle",
  "color": "neutral",
  "highlight": false
})
</script>

<template>
  <UInputTags v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
