import { computed, ref, watch } from 'vue'

export type AppThemeId = 'default' | 'ocean' | 'forest' | 'violet' | 'rose' | 'amber' | 'slate'

export interface AppTheme {
  id: AppThemeId
  label: string
  description: string
  swatch: string
}

export const appThemes: AppTheme[] = [
  { id: 'default', label: 'Nuxt', description: 'Nuxt-inspired green', swatch: '#00dc82' },
  { id: 'ocean', label: 'Ocean', description: 'Clean blue SaaS theme', swatch: '#3b82f6' },
  { id: 'forest', label: 'Forest', description: 'Natural emerald theme', swatch: '#10b981' },
  { id: 'violet', label: 'Violet', description: 'Modern AI/product theme', swatch: '#8b5cf6' },
  { id: 'rose', label: 'Rose', description: 'Warm creative theme', swatch: '#f43f5e' },
  { id: 'amber', label: 'Amber', description: 'Warm dashboard theme', swatch: '#f59e0b' },
  { id: 'slate', label: 'Slate', description: 'Neutral enterprise theme', swatch: '#64748b' },
]

const STORAGE_KEY = 'vue-nuxtui-demo.theme'
const activeTheme = ref<AppThemeId>('default')
let initialized = false

function applyTheme(theme: AppThemeId) {
  if (typeof document === 'undefined') return
  document.documentElement.dataset.appTheme = theme
}

export function useAppTheme() {
  if (!initialized && typeof window !== 'undefined') {
    const saved = window.localStorage.getItem(STORAGE_KEY) as AppThemeId | null
    if (saved && appThemes.some((theme) => theme.id === saved)) {
      activeTheme.value = saved
    }
    applyTheme(activeTheme.value)

    watch(activeTheme, (theme) => {
      applyTheme(theme)
      window.localStorage.setItem(STORAGE_KEY, theme)
    })

    initialized = true
  }

  const currentTheme = computed(
    () => appThemes.find((theme) => theme.id === activeTheme.value) ?? appThemes[0],
  )

  function setTheme(theme: AppThemeId) {
    activeTheme.value = theme
  }

  return {
    themes: appThemes,
    activeTheme,
    currentTheme,
    setTheme,
  }
}
