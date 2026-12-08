<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "orientation": "vertical",
  "variant": "pill",
  "content": false,
  "items": [{"label":"Account"},{"label":"Password"}],
  "class": "w-full"
})
</script>

<template>
  <UTabs v-bind="demoProps" />
</template>
