<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
import { CalendarDate } from '@internationalized/date'
const demoProps = reactive({
  "type": "year",
  "modelValue": new CalendarDate(2022, 1, 1)
})
</script>

<template>
  <UCalendar v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
