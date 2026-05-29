import { defineStore } from 'pinia'
import api from '../services/api'

export const useChatStore = defineStore('chat', {
    state: () => ({
        messages: [],
        loading: false,
        error: null,
    }),
    actions: {
        async sendMessage(content) {
            this.messages.push({ role: 'user', content })
            this.loading = true
            this.error = null
            try {
                const res = await api.chat(this.messages)
                this.messages.push({ role: 'assistant', content: res.data.response })
            } catch (err) {
                const detail = err.response?.data?.detail || 'Failed to reach Sentinel AI'
                this.error = detail
                this.messages.push({ role: 'assistant', content: `⚠ ${detail}` })
            } finally {
                this.loading = false
            }
        },
        clearMessages() {
            this.messages = []
            this.error = null
        },
    },
})
