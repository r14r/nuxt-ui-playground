<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
import { CalendarDate } from '@internationalized/date'
const demoProps = reactive({
  "defaultValue": new CalendarDate(2022, 2, 6)
})
</script>

<template>
  <UInputDate v-bind="demoProps" />
</template>
