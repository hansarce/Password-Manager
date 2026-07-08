// ── User ──────────────────────────────────
export interface User {
  id: string
  email: string
  full_name: string
  avatar_url: string | null
  created_at: string
}

export interface AuthResponse {
  access_token: string
  token_type: string
  user: User
}

// ── Vault ─────────────────────────────────
export type Category = "personal" | "business"

export interface VaultItem {
  id: string
  service_name: string
  website_url: string | null
  username: string
  password: string
  category: Category
  icon_url: string | null
  notes: string | null
  created_at: string
  updated_at: string
}

export interface VaultListResponse {
  items: VaultItem[]
  total: number
}

export interface VaultItemCreate {
  service_name: string
  website_url?: string
  username: string
  password: string
  category: Category
  icon_url?: string
  notes?: string
}

export interface VaultItemUpdate {
  service_name?: string
  website_url?: string
  username?: string
  password?: string
  category?: Category
  icon_url?: string
  notes?: string
}

// ── Security Codes ────────────────────────
export interface RecoveryCode {
  id: string
  code_index: number
  code: string
}

export interface SecurityCode {
  id: string
  service_name: string
  email: string
  category: Category
  icon_url: string | null
  recovery_codes: RecoveryCode[]
  created_at: string
  updated_at: string
}

export interface SecurityCodeCreate {
  service_name: string
  email: string
  category: Category
  icon_url?: string
  recovery_codes: {
    code_index: number
    code: string
  }[]
}