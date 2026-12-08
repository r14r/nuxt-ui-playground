<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "class": "font-bold rounded-full",
  "variant": "subtle"
})
</script>

<template>
  <UKbd v-bind="demoProps">
    K
  </UKbd>
</template>
