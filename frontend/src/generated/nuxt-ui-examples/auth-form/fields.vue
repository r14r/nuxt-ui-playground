<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "fields": [{"name":"email","type":"email","label":"Email","placeholder":"Enter your email","required":true},{"name":"password","type":"password","label":"Password","placeholder":"Enter your password","required":true},{"name":"country","type":"select","label":"Country","placeholder":"Select country","items":[{"label":"United States","value":"us"},{"label":"France","value":"fr"},{"label":"United Kingdom","value":"uk"},{"label":"Australia","value":"au"}]},{"name":"otp","type":"otp","label":"OTP","length":6,"placeholder":"○"},{"name":"remember","type":"checkbox","label":"Remember me","description":"You will be logged in for 30 days."}],
  "class": "max-w-sm"
})
</script>

<template>
  <UAuthForm v-bind="demoProps" />
</template>
