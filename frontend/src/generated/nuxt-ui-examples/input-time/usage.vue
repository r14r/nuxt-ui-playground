<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
import { Time } from '@internationalized/date'
const demoProps = reactive({
  "modelValue": new Time(12, 30, 0)
})
</script>

<template>
  <UInputTime v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
