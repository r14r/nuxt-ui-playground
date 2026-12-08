export interface ComponentMeta { name:string; component:string; category:string; slug:string }
export interface ComponentDemo {
  id: string
  title: string
  section: string
  description: string
  docs_url?: string
  source_url?: string
  source_code: string
  source_kind?: string
  runtime_mode?: string
  runtime_status?: string
  generated_component?: string
  preview?: boolean
  example_props?: Record<string, unknown>
  example_options?: Array<{ name: string; alias?: string; label?: string; default?: unknown; items?: unknown[]; multiple?: boolean }>
  adapter_reasons?: string[]
}

export interface ComponentDetail extends ComponentMeta {
  description: string
  docs_url: string
  github_url: string
  example_code: string
  demos: ComponentDemo[]
  data: Record<string, any>
}

export interface DemoAppMeta {
  slug: string
  name: string
  description: string
  icon: string
  category: string
}

export interface DemoAppDetail extends DemoAppMeta {
  data: Record<string, any>
}

export interface AIService {
  slug: string
  name: string
  description: string
  icon: string
  public_url: string | null
  admin: boolean
  status: string
  detail?: string | null
}

export interface OllamaModel {
  name: string
  model?: string
  modified_at?: string
  size?: number
  digest?: string
  details?: Record<string, any>
}
