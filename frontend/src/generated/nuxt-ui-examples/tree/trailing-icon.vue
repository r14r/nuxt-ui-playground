<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "trailingIcon": "i-lucide-arrow-down",
  "items": [{"label":"app/","defaultExpanded":true,"children":[{"label":"composables/","trailingIcon":"i-lucide-chevron-down","children":[{"label":"useAuth.ts","icon":"i-vscode-icons-file-type-typescript"},{"label":"useUser.ts","icon":"i-vscode-icons-file-type-typescript"}]},{"label":"components/","defaultExpanded":true,"children":[{"label":"Card.vue","icon":"i-vscode-icons-file-type-vue"},{"label":"Button.vue","icon":"i-vscode-icons-file-type-vue"}]}]},{"label":"app.vue","icon":"i-vscode-icons-file-type-vue"},{"label":"nuxt.config.ts","icon":"i-vscode-icons-file-type-nuxt"}],
  "class": "w-60"
})
</script>

<template>
  <UTree v-bind="demoProps" />
</template>
