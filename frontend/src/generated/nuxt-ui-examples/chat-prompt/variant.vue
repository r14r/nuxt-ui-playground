<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "variant": "soft",
  "autofocus": false
})
</script>

<template>
  <UChatPrompt v-bind="demoProps" />
</template>
