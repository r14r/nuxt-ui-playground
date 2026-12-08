<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "name": "John Doe",
  "description": "Software Engineer",
  "avatar": {"src":"https://i.pravatar.cc/150?u=john-doe","loading":"lazy","icon":"i-lucide-image"}
})
</script>

<template>
  <UUser v-bind="demoProps" />
</template>
