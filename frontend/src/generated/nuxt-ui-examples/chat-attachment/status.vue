<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "status": "uploading",
  "name": "quarterly-report.pdf",
  "type": "application/pdf"
})
</script>

<template>
  <UChatAttachment v-bind="demoProps" />
</template>
