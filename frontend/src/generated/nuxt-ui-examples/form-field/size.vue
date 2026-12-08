<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "label": "Email",
  "description": "We'll never share your email with anyone else.",
  "hint": "Optional",
  "help": "Please enter a valid email address.",
  "size": "xl"
})
</script>

<template>
  <UFormField v-bind="demoProps">
    <UInput placeholder="Enter your email" class="w-full" />
  </UFormField>
</template>
