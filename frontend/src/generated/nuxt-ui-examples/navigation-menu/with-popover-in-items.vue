<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "popover": true,
  "collapsed": true,
  "orientation": "vertical",
  "items": [{"- label":"Links","type":"label"},{"- label":"GitHub","icon":"i-simple-icons-github","badge":"6k","to":"https://github.com/nuxt/ui","target":"_blank","tooltip":{"text":"Open on GitHub","kbds":["6k"]}}]
})
</script>

<template>
  <UNavigationMenu v-bind="demoProps" />
</template>
