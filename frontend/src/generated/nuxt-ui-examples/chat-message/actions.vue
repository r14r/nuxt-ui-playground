<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "actions": [{"label":"Copy to clipboard","icon":"i-lucide-copy"}],
  "parts": [{"type":"text","id":"1","text":"Nuxt UI offers several features for building AI chatbots including the ChatMessage, ChatMessages, and ChatPrompt components. Best practices include using the Chat class from AI SDK, implementing proper message styling with variants, and utilizing the built-in actions for message interactions. The components are fully customizable with theming support and responsive design."}],
  "role": "user",
  "id": "1"
})
</script>

<template>
  <UChatMessage v-bind="demoProps" />
</template>
