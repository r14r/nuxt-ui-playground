<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
import { Time } from '@internationalized/date'
const demoProps = reactive({
  "defaultValue": new Time(9, 45, 0)
})
</script>

<template>
  <UInputTime v-bind="demoProps" />
</template>
