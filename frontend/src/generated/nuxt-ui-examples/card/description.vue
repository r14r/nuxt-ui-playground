<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Card with description",
  "description": "Lorem ipsum dolor sit amet, consectetur adipiscing elit.",
  "class": "w-full"
})
</script>

<template>
  <UCard v-bind="demoProps">
    <Placeholder class="h-32" />
  </UCard>
</template>
