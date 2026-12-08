<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "size": "xl"
})
</script>

<template>
  <UAvatarGroup v-bind="demoProps">
    <UAvatar src="https://github.com/benjamincanac.png" alt="Benjamin Canac" loading="lazy" />
  <UAvatar src="https://github.com/HugoRCD.png" alt="Hugo Richard" loading="lazy" />
  <UAvatar src="https://github.com/atinux.png" alt="Sébastien Chopin" loading="lazy" />
  </UAvatarGroup>
</template>
