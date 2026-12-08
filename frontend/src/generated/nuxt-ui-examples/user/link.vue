<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "to": "https://github.com/benjamincanac",
  "target": "_blank",
  "name": "Benjamin Canac",
  "description": "Software Engineer",
  "avatar.src": "https://github.com/benjamincanac.png"
})
</script>

<template>
  <UUser v-bind="demoProps" />
</template>
