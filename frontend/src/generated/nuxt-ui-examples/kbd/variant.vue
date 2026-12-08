<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "color": "neutral",
  "variant": "solid"
})
</script>

<template>
  <UKbd v-bind="demoProps">
    K
  </UKbd>
</template>
