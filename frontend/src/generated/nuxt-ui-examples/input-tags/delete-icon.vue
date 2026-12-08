<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": ["Vue"],
  "deleteIcon": "i-lucide-trash"
})
</script>

<template>
  <UInputTags v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
