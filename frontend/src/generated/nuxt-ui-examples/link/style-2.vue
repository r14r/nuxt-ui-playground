<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "raw": true,
  "to": "/docs/components/link",
  "activeClass": "font-bold",
  "inactiveClass": "text-muted"
})
</script>

<template>
  <ULink v-bind="demoProps">
    Link
  </ULink>
</template>
