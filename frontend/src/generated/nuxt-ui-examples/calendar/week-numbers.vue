<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "weekNumbers": true,
  "fixedWeeks": true
})
</script>

<template>
  <UCalendar v-bind="demoProps" />
</template>
