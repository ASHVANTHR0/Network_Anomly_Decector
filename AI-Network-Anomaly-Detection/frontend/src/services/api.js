import axios from 'axios'

const api = axios.create({
    baseURL: '/api/v1'
})

api.interceptors.request.use(config => {
    const token = localStorage.getItem('token')
    if (token) {
        config.headers.Authorization = `Bearer ${token}`
    }
    return config
})

export default {
    getLogs() {
        return api.get('/logs')
    },
    getStats() {
        return api.get('/stats')
    },
    predict(data) {
        return api.post('/predict', data)
    },
    chat(messages) {
        return api.post('/chat', { messages, model: 'llama3' })
    }
}
