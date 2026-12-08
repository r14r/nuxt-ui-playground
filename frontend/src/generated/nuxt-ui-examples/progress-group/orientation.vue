<script setup lang="ts">
// @ts-nocheck

import { h } from 'vue'

import { reactive } from 'vue'
const demoProps = reactive({
  "orientation": "vertical",
  "items": [{"label":"Read","value":42,"color":"primary"},{"label":"Write","value":18,"color":"info"}],
  "class": "h-48"
})
</script>

<template>
  <UProgressGroup v-bind="demoProps" />
</template>
