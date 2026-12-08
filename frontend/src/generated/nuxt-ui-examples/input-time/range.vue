<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
import { Time } from '@internationalized/date'
const demoProps = reactive({
  "range": true,
  "modelValue": { start: new Time(9, 0, 0), end: new Time(17, 30, 0) }
})
</script>

<template>
  <UInputTime v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
