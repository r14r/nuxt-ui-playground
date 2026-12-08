<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Tailwind CSS",
  "class": "w-96"
})
</script>

<template>
  <UPageCard v-bind="demoProps" />
</template>
