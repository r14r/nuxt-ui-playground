<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "disabled": true
})
</script>

<template>
  <UColorPicker v-bind="demoProps" />
</template>
