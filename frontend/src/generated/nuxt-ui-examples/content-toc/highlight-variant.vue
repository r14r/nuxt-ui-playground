<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "highlight": true,
  "highlightColor": "primary",
  "highlightVariant": "circuit",
  "class": "w-full",
  "links": [{"id":"usage","depth":2,"text":"Usage","children":[{"id":"title","depth":3,"text":"Title"},{"id":"color","depth":3,"text":"Color"},{"id":"highlight","depth":3,"text":"Highlight"},{"id":"highlight-color","depth":3,"text":"Highlight Color"},{"id":"highlight-variant","depth":3,"text":"Highlight Variant"}]},{"id":"examples","depth":2,"text":"Examples","children":[{"id":"within-a-page","depth":3,"text":"Within a Page"}]},{"id":"api","depth":2,"text":"API","children":[{"id":"props","depth":3,"text":"Props"},{"id":"slots","depth":3,"text":"Slots"},{"id":"emits","depth":3,"text":"Emits"}]},{"id":"theme","depth":2,"text":"Theme"}]
})
</script>

<template>
  <UContentToc v-bind="demoProps" />
</template>
