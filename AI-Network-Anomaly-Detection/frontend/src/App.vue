<template>
  <div class="min-h-screen flex flex-col font-sans bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900 text-[#e1e1e3] relative">
    <!-- Background Effects -->
    <div class="fixed inset-0 pointer-events-none opacity-20 z-0">
      <div class="absolute top-0 left-0 w-full h-full bg-[radial-gradient(circle_at_50%_-20%,#a855f722,transparent_50%)]"></div>
      <div class="scanline"></div>
    </div>

    <Navbar />
    
    <div class="flex-1 flex overflow-hidden relative z-10">
      <!-- Sidebar -->
      <aside class="w-64 lg:w-72 border-r border-white/10 hidden lg:block bg-black/30 backdrop-blur-sm flex-shrink-0">
        <div class="flex flex-col h-full py-8">
          <div class="mb-10 px-6">
            <h2 class="text-[10px] font-black text-gray-400 uppercase tracking-[0.3em]">Main Matrix</h2>
            <div class="w-8 h-[2px] bg-purple-500 mt-1 shadow-[0_0_10px_#a855f7]"></div>
          </div>
          
          <nav class="flex-1 space-y-2">
            <router-link 
              to="/" 
              class="sidebar-item"
              :class="$route.path === '/' ? 'sidebar-item-active' : 'sidebar-item-inactive'"
            >
              <LayoutDashboardIcon class="w-4 h-4" />
              <span class="uppercase tracking-widest text-[11px] font-bold">Command Center</span>
            </router-link>
            
            <router-link 
              to="/logs" 
              class="sidebar-item"
              :class="$route.path === '/logs' ? 'sidebar-item-active' : 'sidebar-item-inactive'"
            >
              <ActivityIcon class="w-4 h-4" />
              <span class="uppercase tracking-widest text-[11px] font-bold">Threat Logs</span>
            </router-link>
          </nav>

          <div class="mt-auto px-6">
            <div class="p-5 bg-gradient-to-br from-white/[0.08] to-white/[0.02] border border-white/10 relative group overflow-hidden rounded-2xl">
              <div class="absolute top-0 right-0 w-12 h-12 bg-purple-500/15 -mr-6 -mt-6 rotate-45"></div>
              <div class="flex items-center space-x-3 mb-3">
                <div class="w-2.5 h-2.5 rounded-full bg-green-500 shadow-[0_0_12px_rgba(34,197,94,0.8)] animate-pulse"></div>
                <span class="text-[10px] font-black text-white uppercase tracking-widest">Node Alpha</span>
              </div>
              <p class="text-[9px] text-gray-400 font-mono">PORT: 8000</p>
              <p class="text-[9px] text-gray-400 font-mono mt-1">STATUS: OPERATIONAL</p>
            </div>
          </div>
        </div>
      </aside>

      <!-- Main Content -->
      <main class="flex-1 overflow-y-auto scroll-smooth">
        <div class="p-6 lg:p-10 max-w-[1400px] mx-auto">
          <router-view />
        </div>
        
        <!-- Footer Info -->
        <footer class="p-10 border-t border-white/10 flex justify-between items-center opacity-30 grayscale hover:opacity-100 hover:grayscale-0 transition-all">
          <p class="text-[10px] font-bold uppercase tracking-widest text-gray-400">© {{ currentYear }} NetworkGuard AI Systems</p>
          <div class="flex space-x-4">
             <div v-for="i in 3" :key="i" class="w-2 h-2 border border-gray-400"></div>
          </div>
        </footer>
      </main>
    </div>
  </div>
</template>

<script setup>
import Navbar from './components/Navbar.vue'
import { LayoutDashboardIcon, ActivityIcon } from 'lucide-vue-next'
const currentYear = new Date().getFullYear()
</script>
