<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "to": "",
  "as": "button"
})
</script>

<template>
  <ULink v-bind="demoProps">
    Link
  </ULink>
</template>
