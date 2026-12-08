<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "viewControl": false
})
</script>

<template>
  <UCalendar v-bind="demoProps" />
</template>
