<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "text": "Thinking..."
})
</script>

<template>
  <UChatShimmer v-bind="demoProps" />
</template>
