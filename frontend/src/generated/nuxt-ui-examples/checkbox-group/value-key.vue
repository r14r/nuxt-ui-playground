<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": ["light"],
  "valueKey": "id",
  "items": [{"label":"System","description":"Matches your device settings.","id":"system"},{"label":"Light","description":"Always uses the light theme.","id":"light"},{"label":"Dark","description":"Always uses the dark theme.","id":"dark"}]
})
</script>

<template>
  <UCheckboxGroup v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
