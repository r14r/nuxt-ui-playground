<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
import { Time } from '@internationalized/date'
const demoProps = reactive({
  "hourCycle": 24,
  "defaultValue": new Time(16, 30, 0)
})
</script>

<template>
  <UInputTime v-bind="demoProps" />
</template>
