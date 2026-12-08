<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": ["system"],
  "items": [{"label":"System","description":"Matches your device settings.","value":"system"},{"label":"Light","description":"Always uses the light theme.","value":"light"},{"label":"Dark","description":"Always uses the dark theme.","value":"dark"}]
})
</script>

<template>
  <UCheckboxGroup v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
