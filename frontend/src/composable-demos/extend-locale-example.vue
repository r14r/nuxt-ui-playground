<script setup lang="ts">
import { en } from '@nuxt/ui/locale'
const locale = extendLocale(en, { name: 'Lab English', code: 'en-AU', messages: { commandPalette: { placeholder: 'Search a component...' } } })
</script>
<template><UApp :locale="locale"><UCommandPalette :groups="[{ id: 'lab', items: [{ label: 'ChatAttachment' }, { label: 'ToggleGroup' }] }]" class="h-44" /></UApp></template>
