<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Community",
  "links": [{"label":"Edit this page","icon":"i-lucide-file-pen","to":"https://github.com/nuxt/ui/blob/v4/docs/content/docs/2.components/page-links.md"},{"label":"Star on GitHub","icon":"i-lucide-star","to":"https://github.com/nuxt/ui"},{"label":"Releases","icon":"i-lucide-rocket","to":"https://github.com/nuxt/ui/releases"}]
})
</script>

<template>
  <UPageLinks v-bind="demoProps" />
</template>
