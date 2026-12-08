<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "unmountOnHide": false,
  "items": [{"label":"Account","icon":"i-lucide-user","content":"This is the account content."},{"label":"Password","icon":"i-lucide-lock","content":"This is the password content."}],
  "class": "w-full"
})
</script>

<template>
  <UTabs v-bind="demoProps" />
</template>
