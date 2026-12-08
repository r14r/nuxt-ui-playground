<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "viewport": {"align":"start"},
  "arrow": true,
  "contentOrientation": "vertical",
  "items": [{"label":"Guide","icon":"i-lucide-book-open","to":"/docs/getting-started","children":[{"label":"Introduction","description":"Fully styled and customizable components for Nuxt.","icon":"i-lucide-house"},{"label":"Installation","description":"Learn how to install and configure Nuxt UI in your application.","icon":"i-lucide-cloud-download"},{"label":"Icons","icon":"i-lucide-smile","description":"You have nothing to do, @nuxt/icon will handle it automatically."}]},{"label":"Composables","icon":"i-lucide-database","to":"/docs/composables","children":[{"label":"defineShortcuts","icon":"i-lucide-file-text","description":"Define shortcuts for your application.","to":"/docs/composables/define-shortcuts"},{"label":"useOverlay","icon":"i-lucide-file-text","description":"Display a modal/slideover within your application.","to":"/docs/composables/use-overlay"},{"label":"useToast","icon":"i-lucide-file-text","description":"Display a toast within your application.","to":"/docs/composables/use-toast"}]},{"label":"Components","icon":"i-lucide-box","to":"/docs/components","active":true,"children":[{"label":"Link","icon":"i-lucide-file-text","description":"Use NuxtLink with superpowers.","to":"/docs/components/link"},{"label":"Modal","icon":"i-lucide-file-text","description":"Display a modal within your application.","to":"/docs/components/modal"},{"label":"NavigationMenu","icon":"i-lucide-file-text","description":"Display a list of links.","to":"/docs/components/navigation-menu"},{"label":"Pagination","icon":"i-lucide-file-text","description":"Display a list of pages.","to":"/docs/components/pagination"}]}],
  "class": "w-full justify-center"
})
</script>

<template>
  <UNavigationMenu v-bind="demoProps" />
</template>
