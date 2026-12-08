<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "prevYear": {"color":"primary","variant":"soft"},
  "nextYear": {"color":"primary","variant":"soft"}
})
</script>

<template>
  <UCalendar v-bind="demoProps" />
</template>
