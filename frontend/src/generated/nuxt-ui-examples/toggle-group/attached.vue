<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "attached": true,
  "variant": "outline",
  "activeVariant": "subtle",
  "defaultValue": "week",
  "items": [{"label":"Day","value":"day"},{"label":"Week","value":"week"},{"label":"Month","value":"month"}]
})
</script>

<template>
  <UToggleGroup v-bind="demoProps" />
</template>
