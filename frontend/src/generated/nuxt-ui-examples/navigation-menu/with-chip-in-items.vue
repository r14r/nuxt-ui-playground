<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "collapsed": true,
  "orientation": "vertical",
  "items": [{"- label":"Guide","icon":"i-lucide-book-open","chip":{"color":"error"}},{"- label":"GitHub","icon":"i-simple-icons-github","to":"https://github.com/nuxt/ui","target":"_blank"}]
})
</script>

<template>
  <UNavigationMenu v-bind="demoProps" />
</template>
