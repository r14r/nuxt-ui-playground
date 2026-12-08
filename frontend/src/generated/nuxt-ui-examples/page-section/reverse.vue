<script setup lang="ts">
// @ts-nocheck

import { provide } from 'vue'

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Beautiful Vue UI components",
  "description": "Nuxt UI provides a comprehensive suite of components and utilities to help you build beautiful and accessible web applications with Vue and Nuxt.",
  "icon": "i-lucide-rocket",
  "orientation": "horizontal",
  "reverse": true,
  "features": [{"title":"Icons","description":"Nuxt UI integrates with Nuxt Icon to access over 200,000+ icons from Iconify.","icon":"i-lucide-smile","to":"/docs/getting-started/integrations/icons"},{"title":"Fonts","description":"Nuxt UI integrates with Nuxt Fonts to provide plug-and-play font optimization.","icon":"i-lucide-a-large-small","to":"/docs/getting-started/integrations/fonts"},{"title":"Color Mode","description":"Nuxt UI integrates with Nuxt Color Mode to switch between light and dark.","icon":"i-lucide-sun-moon","to":"/docs/getting-started/integrations/color-mode"}],
  "links": [{"label":"Explore components","to":"/docs/components/app","color":"neutral","variant":"subtle","trailingIcon":"i-lucide-arrow-right"}]
})
</script>

<template>
  <UPageSection v-bind="demoProps">
    <img src="https://picsum.photos/704/1294" width="352" height="647" alt="Illustration" class="w-full rounded-lg" loading="lazy" />
  </UPageSection>
</template>
