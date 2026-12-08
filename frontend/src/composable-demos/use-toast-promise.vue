<script setup lang="ts">
import { ref } from 'vue'
const toast = useToast()
const busy = ref(false)
async function execute(fail: boolean) {
  busy.value = true
  try {
    await toast.promise(new Promise<string>((resolve, reject) => setTimeout(() => fail ? reject(new Error('Demo failed')) : resolve('Saved'), 1200)), { loading: 'Saving…', success: value => ({ title: value, color: 'success' }), error: 'Failed to save' })
  } catch { /* error shown by toast */ } finally { busy.value = false }
}
</script>
<template><div class="flex gap-3"><UButton :disabled="busy" @click="execute(false)">Resolve promise</UButton><UButton :disabled="busy" color="error" variant="outline" @click="execute(true)">Reject promise</UButton></div></template>
