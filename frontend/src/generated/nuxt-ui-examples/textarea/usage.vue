<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": ""
})
</script>

<template>
  <UTextarea v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
