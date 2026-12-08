<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "yearControls": false
})
</script>

<template>
  <UCalendar v-bind="demoProps" />
</template>
