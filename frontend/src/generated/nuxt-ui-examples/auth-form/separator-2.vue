<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Login",
  "description": "Enter your credentials to access your account.",
  "icon": "i-lucide-user",
  "providers": [{"label":"Google","icon":"i-simple-icons-google","color":"neutral","variant":"subtle"},{"label":"GitHub","icon":"i-simple-icons-github","color":"neutral","variant":"subtle"}],
  "fields": [{"name":"email","type":"text","label":"Email"},{"name":"password","type":"password","label":"Password"}],
  "separator": {"icon":"i-lucide-user"},
  "class": "max-w-md"
})
</script>

<template>
  <UAuthForm v-bind="demoProps" />
</template>
