<template>
  <div class="cyber-card p-5 group cursor-default" :class="isRed ? 'cyber-card-red' : ''">
    <div class="flex justify-between items-start mb-6">
      <div class="p-2.5 bg-black border border-cyber-border group-hover:border-cyber-blue/50 transition-colors" :class="isRed ? 'group-hover:border-cyber-red/50' : ''">
        <slot name="icon"></slot>
      </div>
      <div class="flex flex-col items-end">
        <span v-if="trend" :class="`text-[10px] font-black px-1.5 py-0.5 border ${isRed ? 'text-cyber-red border-cyber-red/20 bg-cyber-red/5' : 'text-cyber-green border-cyber-green/20 bg-cyber-green/5'}`">
          {{ trend }}
        </span>
        <div class="flex space-x-0.5 mt-2">
          <div v-for="i in 3" :key="i" class="w-1 h-1 bg-cyber-gray/20"></div>
        </div>
      </div>
    </div>
    
    <div class="relative">
      <h3 class="text-[10px] font-bold text-cyber-gray uppercase tracking-[0.2em] mb-1.5">{{ title }}</h3>
      <p class="text-3xl font-black text-white tabular-nums tracking-tighter">{{ value }}</p>
      
      <!-- Decorative corner -->
      <div class="absolute -bottom-1 -right-1 w-2 h-2 border-b border-r border-cyber-gray/20"></div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
const props = defineProps({
  title: String,
  value: [String, Number],
  trend: String,
  isRed: Boolean
})
</script>
