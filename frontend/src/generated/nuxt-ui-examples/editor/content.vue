<script setup lang="ts">
// @ts-nocheck

import { h } from 'vue'

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": {"type":"doc","content":[{"type":"heading","attrs":{"level":1},"content":[{"type":"text","text":"Hello World"}]},{"type":"paragraph","content":[{"type":"text","text":"This is a "},{"type":"text","marks":[{"type":"bold"}],"text":"rich text"},{"type":"text","text":" editor."}]}]},
  "class": "w-full min-h-21"
})
</script>

<template>
  <UEditor v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
