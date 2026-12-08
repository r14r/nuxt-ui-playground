<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "items": [{"label":"Compute","value":42,"color":"primary"},{"label":"Storage","value":18,"color":"info"},{"label":"Bandwidth","value":9,"color":"warning"}],
  "class": "w-96"
})
</script>

<template>
  <UProgressGroup v-bind="demoProps" />
</template>
