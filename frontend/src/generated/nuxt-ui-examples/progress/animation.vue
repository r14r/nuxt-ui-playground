<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "animation": "swing"
})
</script>

<template>
  <UProgress v-bind="demoProps" />
</template>
