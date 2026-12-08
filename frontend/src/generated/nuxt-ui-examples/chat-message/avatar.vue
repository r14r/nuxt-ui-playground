<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "avatar": {"src":"https://github.com/benjamincanac.png","loading":"lazy"},
  "variant": "soft",
  "side": "right",
  "parts": [{"type":"text","id":"1","text":"Hello! Tell me more about building AI chatbots with Nuxt UI."}],
  "role": "user",
  "id": "1"
})
</script>

<template>
  <UChatMessage v-bind="demoProps" />
</template>
