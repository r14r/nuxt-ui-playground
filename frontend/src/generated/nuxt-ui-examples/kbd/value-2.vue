<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "value": "meta"
})
</script>

<template>
  <UKbd v-bind="demoProps" />
</template>
