<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "defaultValue": "#00BCD4"
})
</script>

<template>
  <UColorPicker v-bind="demoProps" />
</template>
