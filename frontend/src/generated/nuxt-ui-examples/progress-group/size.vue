<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "size": "xl",
  "items": [{"label":"Read","value":42,"color":"primary"},{"label":"Write","value":18,"color":"info"}],
  "class": "w-96"
})
</script>

<template>
  <UProgressGroup v-bind="demoProps" />
</template>
