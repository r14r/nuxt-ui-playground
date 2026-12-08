<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "items": [{"- type":"label","label":"Fruits"},{"- type":"label","label":"Vegetables"}],
  "class": "w-full"
})
</script>

<template>
  <UListbox v-bind="demoProps" />
</template>
