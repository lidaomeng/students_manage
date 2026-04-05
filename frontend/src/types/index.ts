// ── 用户相关 ──────────────────────────────────────────────────────────────────

export interface UserInfo {
  id: number
  username: string
  email: string
  is_active: boolean
  created_at: string
}

export interface TokenResponse {
  access_token: string
  user: UserInfo
}

export interface LoginForm {
  username: string
  password: string
}

export interface RegisterForm {
  username: string
  email: string
  password: string
  confirm_password: string
}

// ── 学生相关 ──────────────────────────────────────────────────────────────────

export type Gender = 'male' | 'female' | 'other'
export type StudentStatus = 'active' | 'graduated' | 'suspended' | 'withdrawn'

export interface Student {
  id: number
  student_no: string
  name: string
  gender: Gender | null
  birth_date: string | null
  phone: string | null
  email: string | null
  address: string | null
  class_name: string | null
  major: string | null
  grade: string | null
  enrollment_date: string | null
  status: StudentStatus
  created_at: string
  updated_at: string
}

export interface StudentCreate {
  student_no: string
  name: string
  gender?: Gender | null
  birth_date?: string | null
  phone?: string | null
  email?: string | null
  address?: string | null
  class_name?: string | null
  major?: string | null
  grade?: string | null
  enrollment_date?: string | null
  status?: StudentStatus
}

export type StudentUpdate = Partial<StudentCreate>

export interface StudentListResponse {
  total: number
  page: number
  page_size: number
  items: Student[]
}

export interface StudentQuery {
  page?: number
  page_size?: number
  name?: string
  student_no?: string
  class_name?: string
  major?: string
  grade?: string
  status?: StudentStatus | ''
}

// ── 通用 ──────────────────────────────────────────────────────────────────────

export interface ApiError {
  detail: string | { msg: string }[]
}
