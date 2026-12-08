<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "id": "splitter-items",
  "items": [{"slot":"sidebar","minSize":15,"maxSize":40,"defaultSize":25,"class":"bg-elevated/50 border border-default rounded-xl items-center justify-center text-muted font-medium"},{"slot":"main","defaultSize":75,"class":"bg-elevated/50 border border-default rounded-xl items-center justify-center text-muted font-medium"}]
})
</script>

<template>
  <USplitter v-bind="demoProps">
    <template #sidebar>
      Sidebar
    </template>
    <template #main>
      Main
    </template>
  </USplitter>
</template>
