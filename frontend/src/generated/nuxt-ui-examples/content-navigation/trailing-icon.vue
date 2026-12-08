<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "class": "w-full",
  "trailingIcon": "i-lucide-arrow-up",
  "navigation": [{"title":"Guide","icon":"i-lucide-book-open","path":"#getting-started","children":null},{"title":"Composables","icon":"i-lucide-database","path":"#composables","children":null}]
})
</script>

<template>
  <UContentNavigation v-bind="demoProps" />
</template>
