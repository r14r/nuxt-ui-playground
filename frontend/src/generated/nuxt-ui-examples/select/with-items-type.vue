<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": "Apple",
  "items": [{"type":"label","label":"Fruits"},"Apple","Banana","Blueberry","Grapes","Pineapple",{"type":"separator"},{"type":"label","label":"Vegetables"},"Aubergine","Broccoli","Carrot","Courgette","Leek"],
  "class": "w-48"
})
</script>

<template>
  <USelect v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
