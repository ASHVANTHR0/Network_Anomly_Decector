import { defineStore } from 'pinia'
import api from '../services/api'

export const useAnomalyStore = defineStore('anomaly', {
    state: () => ({
        logs: [],
        stats: {
            total_requests: 0,
            total_anomalies: 0,
            anomaly_rate: 0
        },
        loading: false,
        error: null
    }),
    actions: {
        async fetchLogs() {
            this.loading = true
            this.error = null
            try {
                const response = await api.getLogs()
                this.logs = response.data
            } catch (error) {
                console.error('Error fetching logs:', error)
                this.error = 'Failed to load traffic logs.'
            } finally {
                this.loading = false
            }
        },
        async fetchStats() {
            this.error = null
            try {
                const response = await api.getStats()
                this.stats = response.data
            } catch (error) {
                console.error('Error fetching stats:', error)
                this.error = 'Failed to load statistics.'
            }
        }
    }
})
