<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "autofocus": false,
  "close": {"color":"primary","variant":"outline","class":"rounded-full"},
  "groups": [{"id":"apps","items":[{"label":"Calendar","icon":"i-lucide-calendar"},{"label":"Music","icon":"i-lucide-music"},{"label":"Maps","icon":"i-lucide-map"}]}],
  "class": "flex-1"
})
</script>

<template>
  <UCommandPalette v-bind="demoProps" />
</template>
