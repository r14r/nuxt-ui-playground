<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Login",
  "description": "Enter your credentials to access your account.",
  "icon": "i-lucide-user",
  "fields": [{"name":"email","type":"text","label":"Email"},{"name":"password","type":"password","label":"Password"}],
  "class": "max-w-md"
})
</script>

<template>
  <UAuthForm v-bind="demoProps" />
</template>
