<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "variant": "button"
})
</script>

<template>
  <UFileUpload v-bind="demoProps" />
</template>
