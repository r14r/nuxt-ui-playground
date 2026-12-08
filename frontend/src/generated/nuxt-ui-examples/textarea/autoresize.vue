<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": "This is a long text that will autoresize the height of the Textarea.",
  "autoresize": true
})
</script>

<template>
  <UTextarea v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
