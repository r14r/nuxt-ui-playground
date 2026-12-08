<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "items": [{"label":"benjamincanac","avatar":{"src":"https://github.com/benjamincanac.png"}},{"label":"HugoRCD","avatar":{"src":"https://github.com/HugoRCD.png"}},{"label":"atinux","avatar":{"src":"https://github.com/atinux.png"}},{"label":"romhml","avatar":{"src":"https://github.com/romhml.png"}}],
  "class": "w-full"
})
</script>

<template>
  <UListbox v-bind="demoProps" />
</template>
