import { computed, ref, type Ref } from 'vue'
export { useRoute, useRouter } from 'vue-router'

export type AsyncDataStatus = 'idle' | 'pending' | 'success' | 'error'

type FetchOptions<T, R = T> = {
  immediate?: boolean
  server?: boolean
  key?: string
  params?: Record<string, unknown> | Ref<Record<string, unknown>>
  query?: Record<string, unknown> | Ref<Record<string, unknown>>
  transform?: (value: T) => R
  default?: () => R
  pick?: string[]
}

function unwrapRecord(value: any) {
  return value && typeof value === 'object' && 'value' in value ? value.value : value
}

function withParams(input: string, params?: any) {
  const raw = unwrapRecord(params)
  if (!raw || typeof raw !== 'object') return input
  const url = new URL(input, window.location.origin)
  for (const [key, value] of Object.entries(raw)) {
    const resolved = unwrapRecord(value)
    if (resolved !== undefined && resolved !== null && resolved !== '') url.searchParams.set(key, String(resolved))
  }
  return url.origin === window.location.origin ? `${url.pathname}${url.search}` : url.toString()
}

export async function $fetch<T = any>(input: string, options: any = {}): Promise<T> {
  const endpoint = ["/api/countries.json", "/api/phone-codes.json"].includes(input) ? input.replace("/api/", "/demo-data/") : input
  const url = withParams(endpoint, options.params ?? options.query)
  const response = await fetch(url, {
    method: options.method ?? 'GET',
    headers: options.headers,
    body: options.body && typeof options.body !== 'string' ? JSON.stringify(options.body) : options.body
  })
  if (!response.ok) throw new Error(`HTTP ${response.status}: ${response.statusText}`)
  const text = await response.text()
  if (!text) return undefined as T
  try { return JSON.parse(text) as T } catch { return text as T }
}

function createFetch<T, R = T>(input: string | Ref<string>, options: FetchOptions<T, R> = {}) {
  const data = ref<any>(options.default?.() ?? null)
  const status = ref<AsyncDataStatus>('idle')
  const error = ref<unknown>(null)

  async function execute() {
    status.value = 'pending'
    error.value = null
    try {
      const url = typeof input === 'string' ? input : input.value
      const raw = await $fetch<T>(url, options)
      data.value = (options.transform ? options.transform(raw) : raw) as unknown as R
      status.value = 'success'
      return data.value
    } catch (err) {
      error.value = err
      status.value = 'error'
      return null
    }
  }

  if (options.immediate !== false) queueMicrotask(() => { void execute() })
  return { data, status, error, execute, refresh: execute, pending: computed(() => status.value === 'pending') }
}

export function useLazyFetch<T = any, R = T>(input: string | Ref<string>, options: FetchOptions<T, R> = {}) {
  return createFetch<T, R>(input, options)
}

export function useFetch<T = any, R = T>(input: string | Ref<string>, options: FetchOptions<T, R> = {}) {
  return createFetch<T, R>(input, options)
}

export async function useAsyncData<T = any>(_key: string, handler: () => Promise<T> | T, _options: any = {}) {
  const data = ref<any>(null)
  const status = ref<AsyncDataStatus>('pending')
  const error = ref<unknown>(null)
  async function execute() {
    status.value = 'pending'
    try {
      data.value = await handler()
      status.value = 'success'
      return data.value
    } catch (err) {
      error.value = err
      status.value = 'error'
      return null
    }
  }
  await execute()
  return { data, status, error, execute, refresh: execute, pending: computed(() => status.value === 'pending') }
}

const state = new Map<string, Ref<any>>()
export function useState<T>(key: string, init?: () => T): Ref<T> {
  if (!state.has(key)) state.set(key, ref(init ? init() : undefined))
  return state.get(key) as Ref<T>
}

export function useCookie<T = string>(key: string, options: { default?: () => T } = {}): Ref<T | undefined> {
  const initial = options.default?.()
  return ref(initial) as Ref<T | undefined>
}

export function useRuntimeConfig() {
  return { public: {} as Record<string, unknown> }
}

export function useHead(_value: any) {}
export function useSeoMeta(_value: any) {}
export function navigateTo(to: string) { window.location.assign(to); return Promise.resolve() }
