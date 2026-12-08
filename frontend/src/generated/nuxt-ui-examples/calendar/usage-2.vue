<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
import { CalendarDate } from '@internationalized/date'
const demoProps = reactive({
  "defaultValue": new CalendarDate(2022, 2, 6)
})
</script>

<template>
  <UCalendar v-bind="demoProps" />
</template>
