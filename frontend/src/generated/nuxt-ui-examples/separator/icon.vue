<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "icon": "i-simple-icons-nuxtdotjs"
})
</script>

<template>
  <USeparator v-bind="demoProps" />
</template>
