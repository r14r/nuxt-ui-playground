<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "max": 512,
  "items": [{"label":"Used","value":128,"color":"primary"},{"label":"Reserved","value":64,"color":"neutral"}],
  "class": "w-96"
})
</script>

<template>
  <UProgressGroup v-bind="demoProps" />
</template>
