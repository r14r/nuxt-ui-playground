<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "defaultValue": ["Vue"]
})
</script>

<template>
  <UInputTags v-bind="demoProps" />
</template>
