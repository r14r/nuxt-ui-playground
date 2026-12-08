<script setup lang="ts">
import { useAppTheme, type AppThemeId } from '../composables/useAppTheme'

const { themes, activeTheme, currentTheme, setTheme } = useAppTheme()

function selectTheme(value: string | number | undefined) {
  if (typeof value === 'string') setTheme(value as AppThemeId)
}
</script>

<template>
  <UPopover>
    <UButton color="neutral" variant="outline" icon="i-lucide-palette">
      <span class="hidden sm:inline">{{ currentTheme.label }}</span>
    </UButton>

    <template #content>
      <div class="w-72 p-3">
        <div class="mb-3">
          <div class="font-medium">Application theme</div>
          <div class="text-xs text-muted">Independent from light/dark mode</div>
        </div>

        <div class="grid grid-cols-1 gap-1">
          <button
            v-for="theme in themes"
            :key="theme.id"
            type="button"
            class="theme-option"
            :class="{ 'theme-option-active': activeTheme === theme.id }"
            @click="selectTheme(theme.id)"
          >
            <span class="theme-swatch" :style="{ backgroundColor: theme.swatch }" />
            <span class="min-w-0 flex-1 text-left">
              <span class="block text-sm font-medium">{{ theme.label }}</span>
              <span class="block truncate text-xs text-muted">{{ theme.description }}</span>
            </span>
            <UIcon v-if="activeTheme === theme.id" name="i-lucide-check" class="size-4 text-primary" />
          </button>
        </div>
      </div>
    </template>
  </UPopover>
</template>
