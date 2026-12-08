<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "numberOfMonths": 3
})
</script>

<template>
  <UCalendar v-bind="demoProps" />
</template>
