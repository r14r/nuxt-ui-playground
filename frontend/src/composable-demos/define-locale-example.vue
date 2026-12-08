<script setup lang="ts">
import { en } from '@nuxt/ui/locale'
const locale = defineLocale({ ...en, name: 'Lab English', messages: { ...en.messages, commandPalette: { ...en.messages.commandPalette, placeholder: 'Find a lab component...' } } })
</script>
<template><UApp :locale="locale"><UCommandPalette :groups="[{ id: 'lab', items: [{ label: 'Chart' }, { label: 'Toggle' }] }]" class="h-44" /></UApp></template>
