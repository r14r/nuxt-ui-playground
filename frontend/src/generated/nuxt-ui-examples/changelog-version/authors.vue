<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Introducing Nuxt UI v3",
  "description": "Nuxt UI v3 is out! After 1500+ commits, this major redesign brings improved accessibility, Tailwind CSS support, and full Vue compatibility.",
  "date": "2025-03-12",
  "image": "https://nuxt.com/assets/blog/nuxt-ui-v3.png",
  "authors": [{"name":"Benjamin Canac","description":"@benjamincanac","avatar":{"src":"https://github.com/benjamincanac.png","loading":"lazy"},"to":"https://x.com/benjamincanac","target":"_blank"},{"name":"Sebastien Chopin","description":"@atinux","avatar":{"src":"https://github.com/atinux.png","loading":"lazy"},"to":"https://x.com/atinux","target":"_blank"},{"name":"Hugo Richard","description":"@hugorcd","avatar":{"src":"https://github.com/hugorcd.png","loading":"lazy"},"to":"https://x.com/hugorcd","target":"_blank"}],
  "class": "w-full",
  "ui.container": "max-w-lg"
})
</script>

<template>
  <UChangelogVersion v-bind="demoProps" />
</template>
