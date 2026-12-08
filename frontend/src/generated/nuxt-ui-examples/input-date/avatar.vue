<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "avatar": {"src":"https://github.com/vuejs.png","loading":"lazy"},
  "size": "md",
  "variant": "outline"
})
</script>

<template>
  <UInputDate v-bind="demoProps" />
</template>
