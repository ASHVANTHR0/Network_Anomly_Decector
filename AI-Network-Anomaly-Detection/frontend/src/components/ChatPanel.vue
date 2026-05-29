<template>
  <!-- Floating toggle button -->
  <button
    @click="isOpen = !isOpen"
    class="fixed bottom-8 right-8 z-50 w-14 h-14 rounded-full bg-gradient-to-br from-purple-600 to-pink-600 flex items-center justify-center shadow-[0_0_30px_rgba(168,85,247,0.6)] hover:shadow-[0_0_50px_rgba(168,85,247,0.9)] hover:scale-110 transition-all duration-300 border border-purple-400/40"
    :title="isOpen ? 'Close AI Chat' : 'Open Sentinel AI'"
  >
    <svg v-if="!isOpen" xmlns="http://www.w3.org/2000/svg" class="w-7 h-7 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9.75 3.104v5.714a2.25 2.25 0 01-.659 1.591L5 14.5M9.75 3.104c-.251.023-.501.05-.75.082m.75-.082a24.301 24.301 0 014.5 0m0 0v5.714c0 .597.237 1.17.659 1.591L19.8 15.3M14.25 3.104c.251.023.501.05.75.082M19.8 15.3l-1.57.393A9.065 9.065 0 0112 15a9.065 9.065 0 00-6.23-.693L5 14.5m14.8.8l1.402 1.402c1 1 .03 2.798-1.329 2.798H4.929c-1.358 0-2.329-1.798-1.33-2.798l1.403-1.403" />
    </svg>
    <svg v-else xmlns="http://www.w3.org/2000/svg" class="w-6 h-6 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
    </svg>
    <!-- Pulse ring when closed -->
    <span v-if="!isOpen" class="absolute w-full h-full rounded-full animate-ping bg-purple-500 opacity-20"></span>
  </button>

  <!-- Chat Panel -->
  <Transition name="chat-slide">
    <div
      v-if="isOpen"
      class="fixed bottom-28 right-8 z-50 w-96 h-[580px] flex flex-col rounded-2xl overflow-hidden border border-white/10 shadow-[0_0_60px_rgba(168,85,247,0.3)] backdrop-blur-2xl"
      style="background: linear-gradient(135deg, rgba(15,5,30,0.97) 0%, rgba(25,5,50,0.97) 100%);"
    >
      <!-- Header -->
      <div class="flex items-center justify-between px-5 py-4 border-b border-white/10 bg-gradient-to-r from-purple-500/10 to-pink-500/5 flex-shrink-0">
        <div class="flex items-center space-x-3">
          <div class="w-2.5 h-2.5 bg-purple-400 rounded-full shadow-[0_0_12px_#a855f7] animate-pulse"></div>
          <span class="text-xs font-black uppercase tracking-[0.3em] text-white">Sentinel AI</span>
          <span class="text-[9px] font-bold text-gray-500 uppercase tracking-wider">llama3</span>
        </div>
        <button
          @click="chatStore.clearMessages()"
          class="text-[9px] font-bold text-gray-500 hover:text-pink-400 uppercase tracking-widest transition-colors"
          title="Clear chat"
        >
          Clear
        </button>
      </div>

      <!-- Messages -->
      <div ref="messagesEl" class="flex-1 overflow-y-auto p-4 space-y-4 scrollbar-chat">
        <!-- Welcome -->
        <div v-if="chatStore.messages.length === 0" class="flex flex-col items-center justify-center h-full space-y-3 text-center px-6">
          <div class="w-12 h-12 rounded-full bg-purple-500/20 border border-purple-500/30 flex items-center justify-center">
            <svg xmlns="http://www.w3.org/2000/svg" class="w-6 h-6 text-purple-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z" />
            </svg>
          </div>
          <p class="text-xs font-bold text-white/70 uppercase tracking-widest">Sentinel AI Online</p>
          <p class="text-[11px] text-gray-500 leading-relaxed">Ask about network threats, anomaly scores, or security best practices.</p>
        </div>

        <!-- Message bubbles -->
        <template v-else>
          <div
            v-for="(msg, i) in chatStore.messages"
            :key="i"
            class="flex"
            :class="msg.role === 'user' ? 'justify-end' : 'justify-start'"
          >
            <!-- AI avatar -->
            <div v-if="msg.role === 'assistant'" class="w-6 h-6 rounded-full bg-purple-500/20 border border-purple-500/30 flex items-center justify-center flex-shrink-0 mt-1 mr-2">
              <span class="text-[8px] font-black text-purple-400">AI</span>
            </div>

            <div
              class="max-w-[80%] rounded-2xl px-4 py-3 text-[12px] leading-relaxed"
              :class="msg.role === 'user'
                ? 'bg-gradient-to-br from-purple-600/80 to-pink-600/60 text-white rounded-br-sm border border-purple-500/30'
                : 'bg-white/[0.06] text-gray-200 rounded-bl-sm border border-white/10'"
            >
              {{ msg.content }}
            </div>
          </div>
        </template>

        <!-- Typing indicator -->
        <div v-if="chatStore.loading" class="flex justify-start">
          <div class="w-6 h-6 rounded-full bg-purple-500/20 border border-purple-500/30 flex items-center justify-center flex-shrink-0 mt-1 mr-2">
            <span class="text-[8px] font-black text-purple-400">AI</span>
          </div>
          <div class="bg-white/[0.06] border border-white/10 rounded-2xl rounded-bl-sm px-4 py-3 flex items-center space-x-1.5">
            <span v-for="n in 3" :key="n" class="w-1.5 h-1.5 bg-purple-400 rounded-full animate-bounce" :style="{ animationDelay: `${(n - 1) * 0.15}s` }"></span>
          </div>
        </div>
      </div>

      <!-- Input -->
      <div class="p-4 border-t border-white/10 bg-black/30 flex-shrink-0">
        <div class="flex items-end space-x-3">
          <textarea
            v-model="inputText"
            @keydown.enter.exact.prevent="send"
            placeholder="Ask Sentinel AI..."
            rows="1"
            class="flex-1 bg-white/[0.06] border border-white/10 rounded-xl px-4 py-3 text-[12px] text-white placeholder-gray-600 resize-none focus:outline-none focus:border-purple-500/50 focus:bg-white/[0.08] transition-all duration-200 scrollbar-chat"
            style="max-height: 100px; overflow-y: auto;"
            :disabled="chatStore.loading"
          ></textarea>
          <button
            @click="send"
            :disabled="chatStore.loading || !inputText.trim()"
            class="w-10 h-10 rounded-xl bg-gradient-to-br from-purple-600 to-pink-600 flex items-center justify-center flex-shrink-0 hover:from-purple-500 hover:to-pink-500 disabled:opacity-40 disabled:cursor-not-allowed transition-all duration-200 hover:shadow-[0_0_20px_rgba(168,85,247,0.5)]"
          >
            <svg xmlns="http://www.w3.org/2000/svg" class="w-4 h-4 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 19l9 2-9-18-9 18 9-2zm0 0v-8" />
            </svg>
          </button>
        </div>
        <p class="text-[9px] text-gray-600 mt-2 uppercase tracking-widest text-center">Enter to send · Powered by Ollama</p>
      </div>
    </div>
  </Transition>
</template>

<script setup>
import { ref, watch, nextTick } from 'vue'
import { useChatStore } from '../store/chatStore'

const chatStore = useChatStore()
const isOpen = ref(false)
const inputText = ref('')
const messagesEl = ref(null)

async function send() {
  const text = inputText.value.trim()
  if (!text || chatStore.loading) return
  inputText.value = ''
  await chatStore.sendMessage(text)
}

watch(
  () => chatStore.messages.length,
  async () => {
    await nextTick()
    if (messagesEl.value) {
      messagesEl.value.scrollTop = messagesEl.value.scrollHeight
    }
  }
)
</script>

<style scoped>
.chat-slide-enter-active,
.chat-slide-leave-active {
  transition: opacity 0.25s ease, transform 0.25s ease;
}
.chat-slide-enter-from,
.chat-slide-leave-to {
  opacity: 0;
  transform: translateY(16px) scale(0.97);
}

.scrollbar-chat::-webkit-scrollbar {
  width: 3px;
}
.scrollbar-chat::-webkit-scrollbar-track {
  background: transparent;
}
.scrollbar-chat::-webkit-scrollbar-thumb {
  background: rgba(168, 85, 247, 0.4);
  border-radius: 2px;
}
</style>
