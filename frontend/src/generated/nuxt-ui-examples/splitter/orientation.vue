<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "id": "splitter-orientation",
  "orientation": "vertical",
  "items": [{"slot":"first","class":"bg-elevated/50 border border-default rounded-xl items-center justify-center text-muted font-medium"},{"slot":"second","class":"bg-elevated/50 border border-default rounded-xl items-center justify-center text-muted font-medium"}]
})
</script>

<template>
  <USplitter v-bind="demoProps">
    <template #first>
      First
    </template>
    <template #second>
      Second
    </template>
  </USplitter>
</template>
