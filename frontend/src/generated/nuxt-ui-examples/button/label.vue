<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "label": "Button"
})
</script>

<template>
  <UButton v-bind="demoProps" />
</template>
