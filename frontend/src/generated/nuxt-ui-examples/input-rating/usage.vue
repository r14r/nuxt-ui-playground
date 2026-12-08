<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": 3
})
</script>

<template>
  <UInputRating v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
