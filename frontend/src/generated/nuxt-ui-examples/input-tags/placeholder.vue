<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "placeholder": "Enter tags..."
})
</script>

<template>
  <UInputTags v-bind="demoProps" />
</template>
