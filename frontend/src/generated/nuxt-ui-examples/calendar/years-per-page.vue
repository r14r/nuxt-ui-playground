<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "type": "year",
  "yearsPerPage": 20
})
</script>

<template>
  <UCalendar v-bind="demoProps" />
</template>
