<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Card with title",
  "class": "w-full"
})
</script>

<template>
  <UCard v-bind="demoProps">
    <Placeholder class="h-32" />
  </UCard>
</template>
