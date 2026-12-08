<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "color": "primary"
})
</script>

<template>
  <UAvatarGroup v-bind="demoProps">
    <UAvatar alt="Benjamin Canac" />
  <UAvatar alt="Hugo Richard" />
  <UAvatar alt="Sébastien Chopin" />
  </UAvatarGroup>
</template>
