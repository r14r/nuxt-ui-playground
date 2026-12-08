<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": "This is a long text that will autoresize the height of the Textarea with a maximum of 4 rows.",
  "maxrows": 4,
  "autoresize": true
})
</script>

<template>
  <UTextarea v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
