<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "collapsed": false,
  "kbds": ["alt","O"]
})
</script>

<template>
  <UContentSearchButton v-bind="demoProps" />
</template>
