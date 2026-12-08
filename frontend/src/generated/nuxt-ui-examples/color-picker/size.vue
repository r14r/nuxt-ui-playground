<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "size": "xl"
})
</script>

<template>
  <UColorPicker v-bind="demoProps" />
</template>
