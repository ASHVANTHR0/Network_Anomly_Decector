<template>
  <div class="min-h-screen flex items-center justify-center bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900 relative overflow-hidden">
    <!-- Background glow -->
    <div class="fixed inset-0 pointer-events-none opacity-20">
      <div class="absolute top-0 left-0 w-full h-full bg-[radial-gradient(circle_at_50%_-20%,#a855f722,transparent_50%)]"></div>
    </div>

    <div class="relative w-full max-w-md px-6">
      <!-- Logo -->
      <div class="flex flex-col items-center mb-10">
        <div class="w-16 h-16 bg-black border border-purple-500/50 flex items-center justify-center rounded-2xl mb-4 shadow-[0_0_30px_#a855f740]">
          <ShieldIcon class="w-8 h-8 text-purple-500" />
        </div>
        <h1 class="font-black text-sm tracking-[0.3em] text-white uppercase">
          NETWORKGUARD<span class="text-purple-500">AI</span>
        </h1>
        <p class="text-[10px] text-gray-400 uppercase tracking-widest mt-1">Secure Access Portal</p>
      </div>

      <!-- Card -->
      <div class="bg-black/40 border border-white/10 rounded-2xl p-8 backdrop-blur-xl shadow-2xl">
        <!-- Tabs -->
        <div class="flex mb-8 bg-white/[0.04] rounded-xl p-1">
          <button
            v-for="tab in ['login', 'register']"
            :key="tab"
            @click="mode = tab"
            :class="[
              'flex-1 py-2 text-[11px] font-black uppercase tracking-widest rounded-lg transition-all duration-200',
              mode === tab
                ? 'bg-purple-600 text-white shadow-[0_0_20px_#a855f760]'
                : 'text-gray-400 hover:text-white'
            ]"
          >
            {{ tab }}
          </button>
        </div>

        <form @submit.prevent="submit" class="space-y-5">
          <!-- Username -->
          <div>
            <label class="block text-[10px] font-black uppercase tracking-widest text-gray-400 mb-2">Username</label>
            <div class="relative">
              <UserIcon class="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-gray-500" />
              <input
                v-model="username"
                type="text"
                required
                autocomplete="username"
                placeholder="Enter username"
                class="w-full bg-white/[0.04] border border-white/10 rounded-xl pl-10 pr-4 py-3 text-sm text-white placeholder-gray-600 focus:outline-none focus:border-purple-500 focus:ring-1 focus:ring-purple-500/50 transition-all"
              />
            </div>
          </div>

          <!-- Password -->
          <div>
            <label class="block text-[10px] font-black uppercase tracking-widest text-gray-400 mb-2">Password</label>
            <div class="relative">
              <LockIcon class="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-gray-500" />
              <input
                v-model="password"
                :type="showPassword ? 'text' : 'password'"
                required
                autocomplete="current-password"
                placeholder="Enter password"
                class="w-full bg-white/[0.04] border border-white/10 rounded-xl pl-10 pr-10 py-3 text-sm text-white placeholder-gray-600 focus:outline-none focus:border-purple-500 focus:ring-1 focus:ring-purple-500/50 transition-all"
              />
              <button type="button" @click="showPassword = !showPassword" class="absolute right-3 top-1/2 -translate-y-1/2 text-gray-500 hover:text-gray-300">
                <EyeIcon v-if="!showPassword" class="w-4 h-4" />
                <EyeOffIcon v-else class="w-4 h-4" />
              </button>
            </div>
          </div>

          <!-- Error -->
          <p v-if="error" class="text-pink-400 text-[11px] font-bold text-center bg-pink-500/10 border border-pink-500/20 rounded-lg py-2 px-3">
            {{ error }}
          </p>

          <!-- Submit -->
          <button
            type="submit"
            :disabled="loading"
            class="w-full py-3 bg-gradient-to-r from-purple-600 to-purple-700 hover:from-purple-500 hover:to-purple-600 disabled:opacity-50 disabled:cursor-not-allowed text-white font-black text-[11px] uppercase tracking-widest rounded-xl transition-all duration-200 shadow-[0_0_20px_#a855f740] hover:shadow-[0_0_30px_#a855f760]"
          >
            <span v-if="loading" class="inline-flex items-center space-x-2">
              <span class="w-3 h-3 border-2 border-white/30 border-t-white rounded-full animate-spin"></span>
              <span>{{ mode === 'login' ? 'Authenticating...' : 'Creating Account...' }}</span>
            </span>
            <span v-else>{{ mode === 'login' ? 'Access System' : 'Create Account' }}</span>
          </button>
        </form>
      </div>

      <p class="text-center text-[9px] text-gray-600 uppercase tracking-widest mt-6">
        © {{ currentYear }} NetworkGuard AI Systems
      </p>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { ShieldIcon, UserIcon, LockIcon, EyeIcon, EyeOffIcon } from 'lucide-vue-next'
import { useAuthStore } from '../store/authStore'

const router = useRouter()
const authStore = useAuthStore()

const mode = ref('login')
const username = ref('')
const password = ref('')
const showPassword = ref(false)
const loading = ref(false)
const error = ref('')
const currentYear = new Date().getFullYear()

async function submit() {
  error.value = ''
  loading.value = true
  try {
    if (mode.value === 'login') {
      await authStore.login(username.value, password.value)
    } else {
      await authStore.register(username.value, password.value)
    }
    router.push('/')
  } catch (err) {
    error.value = err.response?.data?.detail || 'Something went wrong. Please try again.'
  } finally {
    loading.value = false
  }
}
</script>
