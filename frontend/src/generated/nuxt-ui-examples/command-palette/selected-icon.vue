<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "multiple": true,
  "autofocus": false,
  "modelValue": [{"label":"Benjamin Canac","suffix":"benjamincanac","avatar":{"src":"https://github.com/benjamincanac.png","loading":"lazy"}}],
  "selectedIcon": "i-lucide-circle-check",
  "groups": [{"id":"users","label":"Users","items":[{"label":"Benjamin Canac","suffix":"benjamincanac","avatar":{"src":"https://github.com/benjamincanac.png","loading":"lazy"}},{"label":"Hugo Richard","suffix":"HugoRCD","avatar":{"src":"https://github.com/HugoRCD.png","loading":"lazy"}},{"label":"Sébastien Chopin","suffix":"atinux","avatar":{"src":"https://github.com/atinux.png","loading":"lazy"}},{"label":"Romain Hamel","suffix":"romhml","avatar":{"src":"https://github.com/romhml.png","loading":"lazy"}},{"label":"Sandro Circi","suffix":"sandros94","avatar":{"src":"https://github.com/sandros94.png","loading":"lazy"}},{"label":"Jakub Michálek","suffix":"J-Michalek","avatar":{"src":"https://github.com/J-Michalek.png","loading":"lazy"}},{"label":"Alex","suffix":"hywax","avatar":{"src":"https://github.com/hywax.png","loading":"lazy"}},{"label":"Maxime Pauvert","suffix":"maximepvrt","avatar":{"src":"https://github.com/maximepvrt.png","loading":"lazy"}}]}],
  "class": "flex-1"
})
</script>

<template>
  <UCommandPalette v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
