<script setup lang="ts">
import { ref } from 'vue'
const count = ref(0)
defineShortcuts({ shift_k: () => count.value++ })
</script>
<template><div class="space-y-3"><p>Press <UKbd value="shift" /> + <UKbd value="K" /> to increment.</p><UBadge>Count: {{ count }}</UBadge><UButton class="ml-2" @click="count++">Increment</UButton></div></template>
