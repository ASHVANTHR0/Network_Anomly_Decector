<template>
  <div class="min-h-screen text-white font-sans selection:bg-purple-500 selection:text-white relative">
    <!-- Animated Background Grid -->
    <div class="fixed inset-0 pointer-events-none -z-10">
      <div class="absolute inset-0 bg-[radial-gradient(ellipse_at_top,_var(--tw-gradient-stops))] from-purple-500/10 via-transparent to-transparent"></div>
      <div class="absolute inset-0" style="background-image: linear-gradient(rgba(147, 51, 234, 0.05) 1px, transparent 1px), linear-gradient(90deg, rgba(147, 51, 234, 0.05) 1px, transparent 1px); background-size: 50px 50px;"></div>
      <div class="absolute top-1/4 left-1/4 w-96 h-96 bg-purple-500/20 rounded-full blur-3xl animate-pulse-slow"></div>
      <div class="absolute bottom-1/4 right-1/4 w-96 h-96 bg-pink-500/10 rounded-full blur-3xl animate-pulse-slow" style="animation-delay: 2s;"></div>
      <div class="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[600px] h-[600px] bg-blue-500/10 rounded-full blur-3xl animate-pulse-slow" style="animation-delay: 4s;"></div>
    </div>

    <div class="p-6 lg:p-10 relative z-10">

    <!-- Premium Header -->
    <header class="relative mb-10 lg:mb-16 border-l-4 border-purple-500 pl-6 py-4 bg-gradient-to-r from-purple-500/10 to-transparent backdrop-blur-sm rounded-r-2xl">
      <div class="absolute -left-1.5 top-0 w-3 h-3 bg-purple-500 shadow-[0_0_20px_#a855f7] animate-pulse rounded-full"></div>
      <div class="absolute -left-1.5 bottom-0 w-3 h-3 bg-purple-500 shadow-[0_0_20px_#a855f7] animate-pulse rounded-full"></div>
      
      <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-4">
        <div class="flex items-center space-x-4">
          <span class="text-[10px] font-black tracking-[0.5em] text-purple-400 uppercase animate-pulse flex items-center">
            <span class="w-2 h-2 bg-green-500 rounded-full mr-2 shadow-[0_0_10px_#22c55e]"></span>
            System Online
          </span>
          <div class="h-[1px] w-24 bg-gradient-to-r from-purple-500 to-transparent hidden sm:block"></div>
        </div>
        <span class="text-[9px] font-bold text-gray-400/60 uppercase tracking-wider">{{ currentTime }}</span>
      </div>
      
      <h1 class="text-4xl sm:text-5xl lg:text-6xl font-black tracking-tighter uppercase italic leading-none bg-gradient-to-r from-white via-purple-400 to-pink-400 bg-clip-text text-transparent">
        Sentinel <span class="text-purple-400 stroke-text">v1.0</span>
      </h1>
      <p class="text-gray-400 text-xs sm:text-sm mt-2 uppercase tracking-widest font-bold">Neural Network Anomaly Detection System</p>
    </header>

    <!-- Glassmorphism Stats Grid -->
    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 lg:gap-6 mb-8 lg:mb-12">
      <div v-for="(stat, index) in stats" :key="stat.label" 
           class="relative group overflow-hidden bg-gradient-to-br from-white/[0.08] to-white/[0.02] border border-white/10 p-5 lg:p-7 backdrop-blur-xl transition-all duration-500 hover:border-purple-500/50 hover:from-white/[0.12] hover:to-white/[0.04] hover:transform hover:scale-105 hover:shadow-[0_0_40px_rgba(168,85,247,0.4)] rounded-2xl"
           :style="{ animationDelay: `${index * 100}ms` }">
        <div class="absolute top-0 right-0 w-32 h-32 bg-gradient-to-br from-purple-500/30 to-transparent -mr-16 -mt-16 rounded-full blur-2xl group-hover:bg-purple-500/40 transition-all duration-500"></div>
        <div class="absolute bottom-0 left-0 w-20 h-20 bg-gradient-to-tr from-pink-500/20 to-transparent -ml-10 -mb-10 rounded-full blur-xl group-hover:from-pink-500/30 transition-all duration-500"></div>
        
        <div class="relative z-10">
          <p class="text-[10px] lg:text-[11px] font-black text-gray-400 uppercase tracking-widest mb-4 flex items-center">
            <span class="w-2 h-2 bg-purple-500 rounded-full mr-2 animate-pulse shadow-[0_0_10px_#a855f7]"></span>
            {{ stat.label }}
          </p>
          <div class="flex items-end justify-between mb-4">
            <h3 class="text-3xl lg:text-5xl font-black tracking-tighter tabular-nums bg-gradient-to-r from-white via-purple-300 to-purple-400 bg-clip-text text-transparent">{{ stat.value }}</h3>
            <span :class="stat.trendColor" class="text-[10px] lg:text-[11px] font-bold px-3 py-1 border border-current rounded-full backdrop-blur-sm bg-black/30">{{ stat.trend }}</span>
          </div>
          <div class="h-2 bg-white/10 rounded-full overflow-hidden">
            <div class="h-full bg-gradient-to-r from-purple-500 via-purple-400 to-pink-500 rounded-full transition-all duration-1000" :style="{ width: `${stat.progress}%` }"></div>
          </div>
        </div>
      </div>
    </div>

    <!-- Main Control Grid -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 lg:gap-8">
      <!-- Neural Visualization (Chart) -->
      <div class="lg:col-span-8 relative group order-2 lg:order-1">
        <div class="absolute -inset-1 bg-gradient-to-r from-purple-500 via-purple-500/40 to-pink-500/20 opacity-40 group-hover:opacity-70 transition-all duration-500 rounded-2xl blur-md"></div>
        <div class="relative bg-gradient-to-br from-white/[0.08] to-white/[0.02] border border-white/10 p-5 lg:p-8 h-full backdrop-blur-xl rounded-2xl overflow-hidden">
          <div class="absolute top-0 right-0 w-64 h-64 bg-purple-500/15 rounded-full blur-3xl -mr-32 -mt-32"></div>
          
          <div class="flex flex-col sm:flex-row sm:items-center justify-between mb-6 lg:mb-8 relative z-10 gap-4">
            <div class="flex items-center space-x-3 lg:space-x-4">
              <div class="w-2.5 h-2.5 bg-purple-500 rounded-full shadow-[0_0_20px_#a855f7] animate-pulse"></div>
              <h3 class="text-sm lg:text-base font-black uppercase tracking-[0.2em] text-white">Neural Stream Analysis</h3>
              <span class="text-[9px] lg:text-[10px] font-bold text-gray-400/60 uppercase tracking-wider">REAL-TIME</span>
            </div>
            <div class="flex space-x-2">
              <div v-for="n in 4" :key="n" class="w-8 lg:w-10 h-1.5 bg-white/10 rounded-full overflow-hidden">
                <div class="h-full bg-gradient-to-r from-purple-500 to-pink-500 animate-shimmer" :style="{ animationDelay: `${n * 0.3}s` }"></div>
              </div>
            </div>
          </div>
          
          <div class="h-[300px] lg:h-[400px] relative z-10">
            <TrafficChart 
              :data="chartData" 
              :labels="chartLabels" 
              class="filter drop-shadow-[0_0_40px_rgba(168,85,247,0.4)]"
            />
          </div>
          
          <!-- Chart Stats Footer -->
          <div class="mt-4 lg:mt-6 flex flex-col sm:flex-row sm:items-center justify-between text-[10px] lg:text-[11px] font-bold text-gray-400/60 uppercase tracking-wider relative z-10 gap-2">
            <div class="flex items-center space-x-3 lg:space-x-4">
              <span class="flex items-center"><span class="w-2.5 h-2.5 bg-purple-500 rounded-full mr-2 shadow-[0_0_10px_#a855f7]"></span>Normal Traffic</span>
              <span class="flex items-center"><span class="w-2.5 h-2.5 bg-pink-500 rounded-full mr-2 shadow-[0_0_10px_#ec4899]"></span>Anomalies</span>
            </div>
            <span>Update Rate: 5s</span>
          </div>
        </div>
      </div>

      <!-- Live Terminal Feed -->
      <div class="lg:col-span-4 flex flex-col h-full order-1 lg:order-2">
        <div class="bg-gradient-to-br from-black/90 to-black/70 border border-white/10 flex-1 flex flex-col backdrop-blur-xl rounded-2xl overflow-hidden relative min-h-[400px] lg:min-h-0">
          <div class="absolute top-0 right-0 w-32 h-32 bg-pink-500/15 rounded-full blur-3xl -mr-16 -mt-16"></div>
          
          <div class="p-4 lg:p-5 border-b border-white/10 flex items-center justify-between bg-white/[0.03] relative z-10">
            <div class="flex items-center space-x-3">
              <div class="w-2 h-2 bg-pink-500 animate-pulse rounded-full shadow-[0_0_15px_#ec4899]"></div>
              <span class="text-[10px] lg:text-[11px] font-black uppercase tracking-widest text-white">Intercept Feed</span>
              <span class="text-[9px] font-bold text-gray-400/60 uppercase tracking-wider ml-2">LIVE</span>
            </div>
            <div class="flex space-x-1.5">
              <div v-for="i in 3" :key="i" class="w-2 h-2 bg-white/20 rounded-full animate-pulse" :style="{ animationDelay: `${i * 0.2}s` }"></div>
            </div>
          </div>
          
          <div class="flex-1 overflow-y-auto p-4 lg:p-5 space-y-3 lg:space-y-4 max-h-[300px] lg:max-h-[500px] font-mono scrollbar-cyber relative z-10">

            <!-- Error state -->
            <div v-if="store.error" class="flex flex-col items-center justify-center h-32 space-y-2 text-center px-4">
              <p class="text-[10px] font-bold text-pink-500 uppercase tracking-widest">Connection Error</p>
              <p class="text-[9px] text-gray-500">{{ store.error }}</p>
              <button @click="store.fetchLogs()" class="text-[9px] text-purple-400 hover:text-purple-300 underline uppercase tracking-widest mt-1">Retry</button>
            </div>

            <!-- Loading state -->
            <div v-else-if="store.loading && store.logs.length === 0" class="flex flex-col items-center justify-center h-32 space-y-2">
              <div class="w-5 h-5 border-2 border-purple-500 border-t-transparent rounded-full animate-spin"></div>
              <p class="text-[9px] font-bold text-gray-500 uppercase tracking-widest">Intercepting stream...</p>
            </div>

            <!-- Empty state -->
            <div v-else-if="store.logs.length === 0" class="flex flex-col items-center justify-center h-32 space-y-2">
              <div class="w-1.5 h-1.5 bg-gray-600 rounded-full animate-pulse"></div>
              <p class="text-[9px] font-bold text-gray-500 uppercase tracking-widest">Awaiting traffic data</p>
            </div>

            <!-- Data -->
            <template v-else>
              <div v-for="(log, index) in store.logs.slice(0, 15)" :key="log.id"
                   class="group border-l-2 border-white/5 pl-4 lg:pl-5 py-3 hover:border-pink-500 transition-all duration-300 hover:bg-white/[0.03] rounded-r-lg"
                   :style="{ animationDelay: `${index * 50}ms` }">
                <div class="flex items-center justify-between mb-2 text-[9px] lg:text-[10px] font-bold">
                  <span class="text-gray-400/80">{{ new Date(log.timestamp).toLocaleTimeString() }}</span>
                  <span :class="log.is_anomaly ? 'text-pink-500 animate-pulse' : 'text-purple-500'" class="px-2 py-1 border border-current rounded text-[8px] lg:text-[9px]">{{ log.is_anomaly ? '⚠ ALERT' : '✓ NOMINAL' }}</span>
                </div>
                <p class="text-[11px] lg:text-[12px] leading-relaxed" :class="log.is_anomaly ? 'text-white/90' : 'text-white/50'">
                  <span class="text-purple-500">Packet ID</span> #{{ log.id.toString().slice(-4) }} - <span class="text-yellow-400">Entropy:</span> {{ Math.abs(log.score).toFixed(4) }}
                </p>
              </div>
            </template>

          </div>
          
          <div class="p-4 lg:p-5 bg-gradient-to-t from-pink-500/10 to-transparent border-t border-white/5 mt-auto relative z-10">
             <button @click="store.fetchLogs()" class="w-full py-3 lg:py-4 bg-gradient-to-r from-purple-500 to-pink-500 text-white font-black text-[11px] lg:text-xs uppercase tracking-[0.3em] hover:from-purple-400 hover:to-pink-400 transition-all duration-300 hover:shadow-[0_0_40px_rgba(168,85,247,0.6)] rounded-2xl border border-purple-500/30">
               <span class="flex items-center justify-center space-x-2">
                 <svg class="w-4 h-4 lg:w-5 lg:h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"></path></svg>
                 <span>Manual Refresh</span>
               </span>
             </button>
          </div>
        </div>
      </div>
    </div>
    </div>

    <!-- Sentinel AI Chat -->
    <ChatPanel />
  </div>
</template>

<script setup>
import { onMounted, onUnmounted, computed, ref } from 'vue'
import { useAnomalyStore } from '../store/anomalyStore'
import TrafficChart from '../components/TrafficChart.vue'
import ChatPanel from '../components/ChatPanel.vue'

const store = useAnomalyStore()
const currentTime = ref(new Date().toLocaleTimeString([], { hour12: false }))

const stats = computed(() => [
  { label: 'Network Load', value: store.stats.total_requests.toLocaleString(), trend: '+12%', trendColor: 'text-purple-400', progress: Math.min((store.stats.total_requests / 10000) * 100, 100) },
  { label: 'Active Nodes', value: store.logs.length > 0 ? Math.min(store.logs.length, 100).toString() : '0', trend: 'STABLE', trendColor: 'text-green-400', progress: Math.min(store.logs.length, 100) },
  { label: 'Security Alerts', value: store.stats.total_anomalies.toLocaleString(), trend: store.stats.total_anomalies > 0 ? 'CRITICAL' : 'SECURE', trendColor: store.stats.total_anomalies > 0 ? 'text-pink-500' : 'text-green-400', progress: Math.min(store.stats.total_anomalies * 10, 100) },
  { label: 'Model Accuracy', value: store.stats.total_requests > 0 ? ((store.stats.total_requests - store.stats.total_anomalies) / store.stats.total_requests * 100).toFixed(1) + '%' : '100%', trend: 'OPTIMAL', trendColor: 'text-purple-400', progress: store.stats.total_requests > 0 ? ((store.stats.total_requests - store.stats.total_anomalies) / store.stats.total_requests * 100) : 100 }
])

// API returns newest-first. slice(0,20) takes the 20 most recent,
// reverse() puts them in chronological order for the time-series chart (left=older, right=newer).
const chartData = computed(() =>
  store.logs.slice(0, 20).reverse().map(log => log.score)
)

const chartLabels = computed(() =>
  store.logs.slice(0, 20).reverse().map(log =>
    new Date(log.timestamp).toLocaleTimeString([], { minute: '2-digit', second: '2-digit' })
  )
)

let interval = null
let timeInterval = null

onMounted(() => {
  store.fetchStats()
  store.fetchLogs()
  
  // Update current time every second
  timeInterval = setInterval(() => {
    currentTime.value = new Date().toLocaleTimeString([], { hour12: false })
  }, 1000)
  
  // Update stats and logs every 5 seconds
  interval = setInterval(() => {
    store.fetchStats()
    store.fetchLogs()
  }, 5000)
})

onUnmounted(() => {
  if (interval) clearInterval(interval)
  if (timeInterval) clearInterval(timeInterval)
})
</script>

<style scoped>
.stroke-text {
  -webkit-text-stroke: 1px #a855f7;
  color: transparent;
}

@keyframes shimmer {
  0% { transform: translateX(-100%); }
  100% { transform: translateX(100%); }
}

.animate-shimmer {
  animation: shimmer 2s infinite linear;
}

.scrollbar-cyber::-webkit-scrollbar {
  width: 4px;
}
.scrollbar-cyber::-webkit-scrollbar-track {
  background: rgba(255, 255, 255, 0.05);
}
.scrollbar-cyber::-webkit-scrollbar-thumb {
  background: #a855f7;
  box-shadow: 0 0 10px #a855f7;
}
</style>
