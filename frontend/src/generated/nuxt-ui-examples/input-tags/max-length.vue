<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "maxLength": 4
})
</script>

<template>
  <UInputTags v-bind="demoProps" />
</template>
