<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
import { CalendarDate } from '@internationalized/date'
const demoProps = reactive({
  "modelValue": new CalendarDate(2022, 2, 3)
})
</script>

<template>
  <UCalendar v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
