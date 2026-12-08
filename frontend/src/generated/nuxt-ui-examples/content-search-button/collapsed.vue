<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "collapsed": false
})
</script>

<template>
  <UContentSearchButton v-bind="demoProps" />
</template>
