<script setup lang="ts">
// @ts-nocheck

import { h } from 'vue'

import { reactive } from 'vue'
const demoProps = reactive({
  "clear": {"color":"neutral","size":"xl","icon":"i-lucide-arrow-left","class":"rounded-full"},
  "error": {"status":404,"statusText":"Page not found","message":"The page you are looking for does not exist."},
  "class": "!min-h-96"
})
</script>

<template>
  <UError v-bind="demoProps" />
</template>
