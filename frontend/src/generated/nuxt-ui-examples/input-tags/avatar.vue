<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": ["Vue"],
  "avatar": {"src":"https://github.com/vuejs.png","loading":"lazy"},
  "size": "md",
  "variant": "outline"
})
</script>

<template>
  <UInputTags v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
