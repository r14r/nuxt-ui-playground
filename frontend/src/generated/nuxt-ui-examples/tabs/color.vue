<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "color": "neutral",
  "content": false,
  "items": [{"label":"Account"},{"label":"Password"}],
  "class": "w-full"
})
</script>

<template>
  <UTabs v-bind="demoProps" />
</template>
