<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": "Nuxt",
  "avatar": {"src":"https://github.com/nuxt.png","loading":"lazy"},
  "items": ["Nuxt","NuxtHub","NuxtLabs","Nuxt Modules","Nuxt Community"],
  "class": "w-48"
})
</script>

<template>
  <USelectMenu v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
