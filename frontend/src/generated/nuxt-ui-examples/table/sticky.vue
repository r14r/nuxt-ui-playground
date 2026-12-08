<script setup lang="ts">
// @ts-nocheck

import { h } from 'vue'

import { reactive } from 'vue'
const demoProps = reactive({
  "sticky": true,
  "data": [{"id":"4600","date":"2024-03-11T15:30:00","status":"paid","email":"james.anderson@example.com","amount":594},{"id":"4599","date":"2024-03-11T10:10:00","status":"failed","email":"mia.white@example.com","amount":276},{"id":"4598","date":"2024-03-11T08:50:00","status":"refunded","email":"william.brown@example.com","amount":315},{"id":"4597","date":"2024-03-10T19:45:00","status":"paid","email":"emma.davis@example.com","amount":529},{"id":"4596","date":"2024-03-10T15:55:00","status":"paid","email":"ethan.harris@example.com","amount":639},{"id":"4595","date":"2024-03-10T15:55:00","status":"paid","email":"ethan.harris@example.com","amount":639},{"id":"4594","date":"2024-03-10T15:55:00","status":"paid","email":"ethan.harris@example.com","amount":639}],
  "class": "flex-1 max-h-[312px]"
})
</script>

<template>
  <UTable v-bind="demoProps" />
</template>
