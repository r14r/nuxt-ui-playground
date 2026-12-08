<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "status": "submitted",
  "messages": [{"id":"6045235a-a435-46b8-989d-2df38ca2eb47","role":"user","parts":[{"type":"text","text":"Hello, how are you?"}]}],
  "shouldScrollToBottom": false
})
</script>

<template>
  <UChatMessages v-bind="demoProps" />
</template>
