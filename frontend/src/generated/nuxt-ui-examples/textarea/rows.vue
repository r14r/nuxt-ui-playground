<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "rows": 12
})
</script>

<template>
  <UTextarea v-bind="demoProps" />
</template>
