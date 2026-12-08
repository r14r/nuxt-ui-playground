<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "items": [{"label":"bug","chip":{"color":"error"}},{"label":"feature","chip":{"color":"success"}},{"label":"enhancement","chip":{"color":"info"}}],
  "class": "w-full"
})
</script>

<template>
  <UListbox v-bind="demoProps" />
</template>
