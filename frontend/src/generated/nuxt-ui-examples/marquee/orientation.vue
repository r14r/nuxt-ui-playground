<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "orientation": "vertical"
})
</script>

<template>
  <UMarquee v-bind="demoProps">
    <UIcon name="i-simple-icons-github" class="size-10 shrink-0" />
  <UIcon name="i-simple-icons-discord" class="size-10 shrink-0" />
  <UIcon name="i-simple-icons-x" class="size-10 shrink-0" />
  <UIcon name="i-simple-icons-instagram" class="size-10 shrink-0" />
  <UIcon name="i-simple-icons-linkedin" class="size-10 shrink-0" />
  <UIcon name="i-simple-icons-facebook" class="size-10 shrink-0" />
  </UMarquee>
</template>
