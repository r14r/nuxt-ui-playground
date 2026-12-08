<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "label": "Bold",
  "class": "data-[state=on]:ring data-[state=on]:ring-primary"
})
</script>

<template>
  <UToggle v-bind="demoProps" />
</template>
