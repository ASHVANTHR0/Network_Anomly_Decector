import { defineStore } from 'pinia'
import axios from 'axios'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    token: localStorage.getItem('token') || null,
    username: localStorage.getItem('username') || null,
  }),

  getters: {
    isAuthenticated: (state) => !!state.token,
  },

  actions: {
    async login(username, password) {
      const res = await axios.post('/api/v1/auth/login', { username, password })
      this.token = res.data.access_token
      this.username = username
      localStorage.setItem('token', this.token)
      localStorage.setItem('username', username)
    },

    async register(username, password) {
      const res = await axios.post('/api/v1/auth/register', { username, password })
      this.token = res.data.access_token
      this.username = username
      localStorage.setItem('token', this.token)
      localStorage.setItem('username', username)
    },

    logout() {
      this.token = null
      this.username = null
      localStorage.removeItem('token')
      localStorage.removeItem('username')
    },
  },
})
