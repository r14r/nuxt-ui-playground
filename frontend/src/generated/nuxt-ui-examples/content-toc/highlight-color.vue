<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "highlight": true,
  "highlightColor": "neutral",
  "class": "w-full",
  "links": [{"id":"usage","depth":2,"text":"Usage","children":[{"id":"title","depth":3,"text":"Title"},{"id":"color","depth":3,"text":"Color"},{"id":"highlight","depth":3,"text":"Highlight"},{"id":"highlight-color","depth":3,"text":"Highlight Color"},{"id":"highlight-variant","depth":3,"text":"Highlight Variant"}]}]
})
</script>

<template>
  <UContentToc v-bind="demoProps" />
</template>
