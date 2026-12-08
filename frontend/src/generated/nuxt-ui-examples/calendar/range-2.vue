<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
import { CalendarDate } from '@internationalized/date'
const demoProps = reactive({
  "type": "month",
  "range": true,
  "modelValue": { start: new CalendarDate(2022, 2, 1), end: new CalendarDate(2022, 6, 1) }
})
</script>

<template>
  <UCalendar v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
