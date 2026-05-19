<template>
  <nav class="h-16 lg:h-20 border-b border-white/10 bg-black/30 backdrop-blur-xl flex items-center justify-between px-6 lg:px-8 sticky top-0 z-50 shadow-lg">
    <div class="flex items-center space-x-4 lg:space-x-6">
      <div class="relative group">
        <div class="absolute -inset-1 bg-gradient-to-r from-purple-500 to-pink-500/50 rounded-xl opacity-30 group-hover:opacity-70 blur transition duration-300"></div>
        <div class="relative w-10 h-10 lg:w-12 lg:h-12 bg-black border border-purple-500/50 flex items-center justify-center rounded-xl group-hover:border-purple-500 transition-all duration-300">
          <ShieldIcon class="w-5 h-5 lg:w-6 lg:h-6 text-purple-500" />
        </div>
      </div>
      <div>
        <span class="font-black text-xs lg:text-sm tracking-[0.3em] text-white">NETWORKGUARD<span class="text-purple-500">AI</span></span>
        <div class="flex items-center space-x-2 mt-0.5">
          <div class="w-1.5 h-1.5 bg-green-500 rounded-full animate-pulse shadow-[0_0_10px_#22c55e]"></div>
          <span class="text-[8px] lg:text-[9px] font-bold text-gray-400 uppercase tracking-widest leading-none">V.4.0 SYSTEM LIVE</span>
        </div>
      </div>
    </div>

    <div class="flex items-center space-x-4 lg:space-x-6">
      <div class="hidden md:flex items-center space-x-2 px-4 py-2 bg-white/[0.03] border border-white/10 rounded-xl">
        <div class="w-2 h-2 bg-green-500 rounded-full animate-pulse shadow-[0_0_10px_#22c55e]"></div>
        <span class="text-[9px] lg:text-[10px] font-bold text-gray-400 uppercase tracking-wider">Secure Connection</span>
      </div>

      <div class="flex items-center space-x-3 lg:space-x-4">
        <button class="relative p-2 lg:p-2.5 hover:bg-white/[0.05] rounded-xl transition-all duration-300 group">
          <BellIcon class="w-4 h-4 lg:w-5 lg:h-5 text-gray-400 group-hover:text-purple-500 transition-colors" />
          <span class="absolute top-1 right-1 w-2 h-2 bg-pink-500 rounded-full animate-pulse shadow-[0_0_8px_#ec4899]"></span>
        </button>

        <!-- User info + logout -->
        <div v-if="authStore.isAuthenticated" class="flex items-center space-x-2">
          <div class="hidden sm:flex items-center space-x-2 px-3 py-1.5 bg-white/[0.04] border border-white/10 rounded-xl">
            <UserIcon class="w-3.5 h-3.5 text-purple-400" />
            <span class="text-[10px] font-bold text-gray-300 uppercase tracking-wider">{{ authStore.username }}</span>
          </div>
          <button
            @click="logout"
            title="Logout"
            class="p-2 lg:p-2.5 hover:bg-red-500/10 border border-transparent hover:border-red-500/30 rounded-xl transition-all duration-300 group"
          >
            <LogOutIcon class="w-4 h-4 lg:w-5 lg:h-5 text-gray-400 group-hover:text-red-400 transition-colors" />
          </button>
        </div>

        <router-link v-else to="/login" class="p-2 lg:p-2.5 hover:bg-white/[0.05] rounded-xl transition-all duration-300 group">
          <UserIcon class="w-4 h-4 lg:w-5 lg:h-5 text-gray-400 group-hover:text-purple-500 transition-colors" />
        </router-link>
      </div>
    </div>
  </nav>
</template>

<script setup>
import { useRouter } from 'vue-router'
import { ShieldIcon, UserIcon, BellIcon, LogOutIcon } from 'lucide-vue-next'
import { useAuthStore } from '../store/authStore'

const router = useRouter()
const authStore = useAuthStore()

function logout() {
  authStore.logout()
  router.push('/login')
}
</script>
