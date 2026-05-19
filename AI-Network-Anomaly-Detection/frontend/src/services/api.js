import axios from 'axios'

const api = axios.create({
    baseURL: '/api/v1'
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
    }
}
