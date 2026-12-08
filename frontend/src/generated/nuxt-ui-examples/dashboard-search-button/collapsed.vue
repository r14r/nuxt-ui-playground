<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "collapsed": true
})
</script>

<template>
  <UDashboardSearchButton v-bind="demoProps" />
</template>
