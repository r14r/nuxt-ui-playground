<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "streaming": true,
  "text": "The user is asking about Vue components...",
  "shimmer": {"duration":2,"spread":2},
  "class": "w-60"
})
</script>

<template>
  <UChatReasoning v-bind="demoProps" />
</template>
