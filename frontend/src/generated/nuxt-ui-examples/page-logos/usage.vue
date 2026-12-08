<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "items": ["i-simple-icons-github","i-simple-icons-discord","i-simple-icons-x","i-simple-icons-instagram","i-simple-icons-linkedin","i-simple-icons-facebook"],
  "class": "mb-10"
})
</script>

<template>
  <UPageLogos v-bind="demoProps" />
</template>
