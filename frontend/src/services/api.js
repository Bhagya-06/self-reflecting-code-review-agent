import axios from 'axios'

const API_BASE = 'http://localhost:8000'

export function reviewCode(code, apiKey) {
  return axios.post(`${API_BASE}/review`, { code, api_key: apiKey }, { timeout: 120000 })
}
