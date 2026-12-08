<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "viewControl": {"color":"primary","variant":"soft"}
})
</script>

<template>
  <UCalendar v-bind="demoProps" />
</template>
