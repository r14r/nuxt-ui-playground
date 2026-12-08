<script setup lang="ts">
import { ref } from 'vue'
const last = ref('No action yet')
const items = [{ label: 'Save', kbds: ['shift', 'S'], onSelect: () => { last.value = 'Saved' } }, { label: 'Copy', kbds: ['shift', 'C'], onSelect: () => { last.value = 'Copied' } }]
defineShortcuts(extractShortcuts(items))
</script>
<template><div class="space-y-4"><UDropdownMenu :items="items"><UButton>Actions</UButton></UDropdownMenu><p>Use Shift+S or Shift+C. {{ last }}</p></div></template>
