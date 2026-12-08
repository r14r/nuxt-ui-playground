<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "color": "primary",
  "variant": "card",
  "defaultValue": ["system"],
  "items": [{"label":"System","value":"system","description":"Matches your device settings."},{"label":"Light","value":"light","description":"Always uses the light theme."},{"label":"Dark","value":"dark","description":"Always uses the dark theme."}]
})
</script>

<template>
  <UCheckboxGroup v-bind="demoProps" />
</template>
