<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
import { CalendarDate } from '@internationalized/date'
const demoProps = reactive({
  "multiple": true,
  "modelValue": [new CalendarDate(2022, 2, 4), new CalendarDate(2022, 2, 6), new CalendarDate(2022, 2, 8)]
})
</script>

<template>
  <UCalendar v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
