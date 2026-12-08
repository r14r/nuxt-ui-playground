<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "status": true,
  "max": 128,
  "items": [{"label":"System","value":24,"color":"neutral"},{"label":"Apps","value":8,"color":"error"},{"label":"Multimedia","value":42,"color":"success"}],
  "class": "w-96"
})
</script>

<template>
  <UProgressGroup v-bind="demoProps" />
</template>
