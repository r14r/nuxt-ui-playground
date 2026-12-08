<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "avatar": {"src":"https://github.com/nuxt.png","loading":"lazy"}
})
</script>

<template>
  <USeparator v-bind="demoProps" />
</template>
