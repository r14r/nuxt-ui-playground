<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "disabled": true,
  "items": [{"label":"app","icon":"i-lucide-folder","defaultExpanded":true,"children":[{"label":"composables","icon":"i-lucide-folder","children":[{"label":"useAuth.ts","icon":"i-vscode-icons-file-type-typescript"},{"label":"useUser.ts","icon":"i-vscode-icons-file-type-typescript"}]},{"label":"components","icon":"i-lucide-folder","children":[{"label":"Home","icon":"i-lucide-folder","children":[{"label":"Card.vue","icon":"i-vscode-icons-file-type-vue"},{"label":"Button.vue","icon":"i-vscode-icons-file-type-vue"}]}]}]},{"label":"app.vue","icon":"i-vscode-icons-file-type-vue"},{"label":"nuxt.config.ts","icon":"i-vscode-icons-file-type-nuxt"}],
  "class": "w-60"
})
</script>

<template>
  <UTree v-bind="demoProps" />
</template>
