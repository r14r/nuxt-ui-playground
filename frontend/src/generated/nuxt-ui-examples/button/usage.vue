<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({

})
</script>

<template>
  <UButton v-bind="demoProps">
    Button
  </UButton>
</template>
