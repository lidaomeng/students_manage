import request from './request'
import type { Student, StudentCreate, StudentUpdate, StudentListResponse, StudentQuery } from '@/types'

export const studentApi = {
  list(params: StudentQuery) {
    return request.get<StudentListResponse>('/students', { params })
  },
  get(id: number) {
    return request.get<Student>(`/students/${id}`)
  },
  create(data: StudentCreate) {
    return request.post<Student>('/students', data)
  },
  update(id: number, data: StudentUpdate) {
    return request.put<Student>(`/students/${id}`, data)
  },
  remove(id: number) {
    return request.delete(`/students/${id}`)
  }
}
