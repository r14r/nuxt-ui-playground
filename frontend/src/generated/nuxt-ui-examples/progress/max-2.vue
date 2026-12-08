<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": 3,
  "max": ["Waiting...","Cloning...","Migrating...","Deploying...","Done!"]
})
</script>

<template>
  <UProgress v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
