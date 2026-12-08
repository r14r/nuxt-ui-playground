<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "name": "John Doe",
  "description": "Software Engineer",
  "avatar.src": "https://i.pravatar.cc/150?u=john-doe",
  "chip": {"color":"primary","position":"top-right"}
})
</script>

<template>
  <UUser v-bind="demoProps" />
</template>
