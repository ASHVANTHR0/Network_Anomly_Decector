<template>
  <div class="space-y-6 relative">
    <!-- Background Effects -->
    <div class="fixed inset-0 pointer-events-none -z-10">
      <div class="absolute top-0 right-0 w-96 h-96 bg-pink-500/10 rounded-full blur-3xl"></div>
      <div class="absolute bottom-0 left-0 w-96 h-96 bg-purple-500/10 rounded-full blur-3xl"></div>
    </div>

    <div class="relative z-10">

    <!-- Header -->
    <div class="flex flex-col lg:flex-row lg:items-end justify-between gap-6 border-b border-white/10 pb-6 lg:pb-8 bg-gradient-to-r from-pink-500/10 to-transparent pl-4 rounded-r-2xl">
      <div>
        <div class="flex items-center space-x-3 mb-2">
          <div class="w-2.5 h-2.5 bg-pink-500 animate-pulse shadow-[0_0_15px_#ec4899] rounded-full"></div>
          <h1 class="text-xs font-black text-pink-500 uppercase tracking-[0.4em]">Historical Data Matrix</h1>
        </div>
        <h2 class="text-3xl lg:text-4xl font-black text-white tracking-tight uppercase italic bg-gradient-to-r from-white to-pink-500/80 bg-clip-text text-transparent">Comprehensive Threat Logs</h2>
      </div>

      <div class="flex items-center gap-3 flex-wrap">
        <!-- Status Filter Tabs -->
        <div class="flex bg-white/[0.03] border border-white/10 rounded-xl p-1 gap-1">
          <button
            v-for="tab in statusTabs"
            :key="tab.value"
            @click="statusFilter = tab.value"
            :class="statusFilter === tab.value
              ? 'bg-purple-500/20 text-purple-400 border border-purple-500/30'
              : 'text-gray-400 hover:text-white border border-transparent'"
            class="px-3 py-1.5 text-[10px] font-black uppercase tracking-widest rounded-lg transition-all duration-200"
          >
            {{ tab.label }}
          </button>
        </div>

        <!-- Search -->
        <div class="relative">
          <SearchIcon class="w-4 h-4 absolute left-3 top-1/2 -translate-y-1/2 text-gray-400" />
          <input
            v-model="searchQuery"
            type="text"
            placeholder="FILTER BY ATTRIBUTE..."
            class="bg-white/[0.05] border border-white/10 pl-10 pr-4 py-2.5 text-[10px] font-bold uppercase tracking-widest text-white focus:border-purple-500 focus:outline-none transition-all duration-300 w-64 hover:border-purple-500/30 focus:shadow-[0_0_20px_rgba(168,85,247,0.3)] rounded-xl"
          />
        </div>
      </div>
    </div>

    <!-- Logs Table -->
    <div class="bg-gradient-to-br from-white/[0.08] to-white/[0.02] border border-white/10 backdrop-blur-xl rounded-2xl overflow-hidden">
      <div class="overflow-x-auto">
        <table class="w-full">
          <thead>
            <tr>
              <th class="px-5 py-5 text-left text-[10px] font-black text-gray-400 uppercase tracking-widest border-b border-white/10 bg-white/[0.03]">Timestamp</th>
              <th class="px-5 py-5 text-left text-[10px] font-black text-gray-400 uppercase tracking-widest border-b border-white/10 bg-white/[0.03]">Status</th>
              <th class="px-5 py-5 text-left text-[10px] font-black text-gray-400 uppercase tracking-widest border-b border-white/10 bg-white/[0.03]">Traffic Type</th>
              <th class="px-5 py-5 text-left text-[10px] font-black text-gray-400 uppercase tracking-widest border-b border-white/10 bg-white/[0.03]">Source / Dest Bytes</th>
              <th class="px-5 py-5 text-left text-[10px] font-black text-gray-400 uppercase tracking-widest border-b border-white/10 bg-white/[0.03]">Duration</th>
              <th class="px-5 py-5 text-right text-[10px] font-black text-gray-400 uppercase tracking-widest border-b border-white/10 bg-white/[0.03]">Threat Score</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-white/5">
            <!-- Empty state -->
            <tr v-if="paginatedLogs.length === 0">
              <td colspan="6" class="px-5 py-16 text-center">
                <div class="flex flex-col items-center space-y-3">
                  <div class="w-12 h-12 border border-white/10 rounded-xl flex items-center justify-center">
                    <SearchIcon class="w-5 h-5 text-gray-500" />
                  </div>
                  <p class="text-[11px] font-bold text-gray-500 uppercase tracking-widest">No records found</p>
                  <p class="text-[10px] text-gray-600">Try adjusting your search or filter criteria</p>
                </div>
              </td>
            </tr>

            <tr
              v-for="log in paginatedLogs"
              :key="log.id"
              class="group hover:bg-white/[0.03] transition-all duration-300"
            >
              <td class="px-5 py-5 font-mono text-gray-400 group-hover:text-white transition-colors text-xs">
                {{ new Date(log.timestamp).toLocaleString() }}
              </td>
              <td class="px-5 py-5">
                <span
                  :class="log.is_anomaly
                    ? 'bg-pink-500/10 text-pink-500 border-pink-500/20 hover:bg-pink-500/20'
                    : 'bg-green-500/10 text-green-500 border-green-500/20 hover:bg-green-500/20'"
                  class="px-3 py-1 text-[10px] font-bold uppercase tracking-tighter border transition-all duration-300 rounded-full"
                >
                  {{ log.is_anomaly ? '⚠ ANOMALY' : '✓ NORMAL' }}
                </span>
              </td>
              <td class="px-5 py-5 uppercase text-[11px] font-black tracking-tighter text-white/80">
                TCP / TLS 1.3
              </td>
              <td class="px-5 py-5 text-gray-400 font-mono text-xs">
                <span class="text-purple-500">{{ (log.src_bytes ?? 0).toLocaleString() }}</span>
                <span class="mx-2 text-white/10">|</span>
                <span class="text-green-500">{{ (log.dst_bytes ?? 0).toLocaleString() }}</span>
              </td>
              <td class="px-5 py-5 text-gray-400 font-mono text-xs">
                {{ (log.duration ?? 0).toFixed(2) }}ms
              </td>
              <td class="px-5 py-5 text-right tabular-nums font-black text-sm" :class="log.is_anomaly ? 'text-pink-500 shadow-red' : 'text-purple-500 shadow-blue'">
                {{ (Math.abs(log.score) * 100).toFixed(2) }}%
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- Pagination / Info -->
      <div class="px-6 py-5 bg-black/40 border-t border-white/10 flex flex-col sm:flex-row justify-between items-center backdrop-blur-sm rounded-b-2xl gap-4">
        <div class="text-[10px] font-bold text-gray-400 uppercase tracking-widest flex items-center space-x-2">
          <span class="w-2 h-2 bg-purple-500 rounded-full animate-pulse shadow-[0_0_10px_#a855f7]"></span>
          <span>
            Showing {{ paginatedLogs.length }} of {{ filteredLogs.length }} events
            <span v-if="statusFilter !== 'all' || searchQuery.trim()" class="text-gray-500 normal-case tracking-normal"> ({{ store.logs.length }} total)</span>
          </span>
        </div>
        <div class="flex items-center space-x-3">
          <span class="text-[10px] font-bold text-gray-500 uppercase tracking-wider">
            Page {{ currentPage }} / {{ totalPages }}
          </span>
          <div class="flex space-x-2">
            <button
              @click="currentPage--"
              :disabled="currentPage <= 1"
              class="px-5 py-2.5 border border-white/10 text-[10px] font-black text-gray-400 hover:border-purple-500 hover:text-purple-500 hover:bg-purple-500/5 transition-all duration-300 rounded-xl disabled:opacity-30 disabled:cursor-not-allowed"
            >PREV</button>
            <button
              @click="currentPage++"
              :disabled="currentPage >= totalPages"
              class="px-5 py-2.5 border border-white/10 text-[10px] font-black text-gray-400 hover:border-purple-500 hover:text-purple-500 hover:bg-purple-500/5 transition-all duration-300 rounded-xl disabled:opacity-30 disabled:cursor-not-allowed"
            >NEXT</button>
          </div>
        </div>
      </div>
    </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref, computed, watch } from 'vue'
import { useAnomalyStore } from '../store/anomalyStore'
import { SearchIcon } from 'lucide-vue-next'

const store = useAnomalyStore()

const searchQuery = ref('')
const statusFilter = ref('all')
const currentPage = ref(1)
const PAGE_SIZE = 10

const statusTabs = [
  { label: 'All', value: 'all' },
  { label: 'Anomaly', value: 'anomaly' },
  { label: 'Normal', value: 'normal' },
]

const filteredLogs = computed(() => {
  let logs = store.logs
  if (statusFilter.value === 'anomaly') logs = logs.filter(l => l.is_anomaly)
  else if (statusFilter.value === 'normal') logs = logs.filter(l => !l.is_anomaly)
  if (searchQuery.value.trim()) {
    const q = searchQuery.value.toLowerCase()
    logs = logs.filter(l =>
      String(l.id).includes(q) ||
      new Date(l.timestamp).toLocaleString().toLowerCase().includes(q) ||
      String(l.score).includes(q)
    )
  }
  return logs
})

const totalPages = computed(() => Math.max(1, Math.ceil(filteredLogs.value.length / PAGE_SIZE)))

const paginatedLogs = computed(() => {
  const start = (currentPage.value - 1) * PAGE_SIZE
  return filteredLogs.value.slice(start, start + PAGE_SIZE)
})

// Reset to page 1 when search or filter changes
watch([searchQuery, statusFilter], () => {
  currentPage.value = 1
})

onMounted(() => {
  store.fetchLogs()
})
</script>

<style scoped>
.shadow-red {
  text-shadow: 0 0 10px rgba(255, 0, 60, 0.5);
}

.shadow-blue {
  text-shadow: 0 0 10px rgba(0, 242, 255, 0.5);
}
</style>
