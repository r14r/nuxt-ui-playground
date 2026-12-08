<script setup lang="ts">
// @ts-nocheck

import LazyUseOverlayModalExample from '../generated/helpers/UseOverlayModalExample.vue'

const overlay = useOverlay()

const modal = overlay.create(LazyUseOverlayModalExample)
</script>

<template>
  <UButton label="Open modal" @click="modal.open()" />
</template>
