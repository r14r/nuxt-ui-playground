<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
import { CalendarDate } from '@internationalized/date'
const demoProps = reactive({
  "range": true,
  "modelValue": { start: new CalendarDate(2022, 2, 3), end: new CalendarDate(2022, 2, 20) }
})
</script>

<template>
  <UInputDate v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
