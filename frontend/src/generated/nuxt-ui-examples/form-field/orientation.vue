<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "orientation": "horizontal",
  "label": "Email",
  "help": "Please enter a valid email address.",
  "class": "w-72"
})
</script>

<template>
  <UFormField v-bind="demoProps">
    <UInput placeholder="Enter your email" class="w-full" />
  </UFormField>
</template>
