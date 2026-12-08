<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({

})
</script>

<template>
  <UBadge v-bind="demoProps">
    Badge
  </UBadge>
</template>
