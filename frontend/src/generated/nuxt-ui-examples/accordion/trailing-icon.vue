<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "class": "px-4",
  "trailingIcon": "i-lucide-arrow-down",
  "items": [{"label":"Icons","icon":"i-lucide-smile","content":"You have nothing to do, @nuxt/icon will handle it automatically.","trailingIcon":"i-lucide-plus"},{"label":"Colors","icon":"i-lucide-swatch-book","content":"Choose a primary and a neutral color from your Tailwind CSS theme."},{"label":"Components","icon":"i-lucide-box","content":"You can customize components by using the `class` / `ui` props or in your app.config.ts."}]
})
</script>

<template>
  <UAccordion v-bind="demoProps" />
</template>
