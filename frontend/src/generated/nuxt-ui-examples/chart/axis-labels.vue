<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "aspectRatio": 2.77,
  "initialWidth": 832,
  "xLabel": "Month",
  "yLabel": "Visitors",
  "data": [{"month":"January","desktop":186,"mobile":80},{"month":"February","desktop":305,"mobile":200},{"month":"March","desktop":237,"mobile":120},{"month":"April","desktop":73,"mobile":190},{"month":"May","desktop":209,"mobile":130},{"month":"June","desktop":214,"mobile":140}],
  "index": "month",
  "categories": [{"key":"desktop","label":"Desktop"},{"key":"mobile","label":"Mobile"}]
})
</script>

<template>
  <UChart v-bind="demoProps" />
</template>
