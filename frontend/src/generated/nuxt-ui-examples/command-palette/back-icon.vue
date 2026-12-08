<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "autofocus": false,
  "back": true,
  "backIcon": "i-lucide-house",
  "groups": [{"id":"actions","items":[{"label":"Share","icon":"i-lucide-share","children":[{"label":"Email","icon":"i-lucide-mail"},{"label":"Copy","icon":"i-lucide-copy"},{"label":"Link","icon":"i-lucide-link"}]}]}],
  "class": "flex-1"
})
</script>

<template>
  <UCommandPalette v-bind="demoProps" />
</template>
