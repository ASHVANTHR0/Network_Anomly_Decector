<template>
  <div class="h-full w-full relative">
    <Line :data="chartData" :options="chartOptions" />
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { Line } from 'vue-chartjs'
import {
  Chart as ChartJS,
  Title,
  Tooltip,
  Legend,
  LineElement,
  LinearScale,
  PointElement,
  CategoryScale,
  Filler
} from 'chart.js'

ChartJS.register(
  Title,
  Tooltip,
  Legend,
  LineElement,
  LinearScale,
  PointElement,
  CategoryScale,
  Filler
)

const props = defineProps({
  data: Array,
  labels: Array,
  compact: Boolean
})

const chartData = computed(() => ({
  labels: props.labels,
  datasets: [
    {
      label: 'Anomaly Score',
      backgroundColor: (context) => {
        const chart = context.chart;
        const { ctx, chartArea } = chart;
        if (!chartArea) return 'rgba(168, 85, 247, 0.05)';
        // Recreate on every call so the gradient always matches the current canvas size.
        // Caching by dimensions caused stale gradients after browser resize.
        const gradient = ctx.createLinearGradient(0, chartArea.top, 0, chartArea.bottom);
        gradient.addColorStop(0, 'rgba(168, 85, 247, 0.15)');
        gradient.addColorStop(0.5, 'rgba(168, 85, 247, 0.05)');
        gradient.addColorStop(1, 'rgba(168, 85, 247, 0)');
        return gradient;
      },
      borderColor: '#a855f7',
      borderWidth: 2,
      data: props.data,
      tension: 0.4,
      pointRadius: 0,
      pointHoverRadius: 6,
      pointHoverBackgroundColor: '#a855f7',
      pointHoverBorderColor: '#fff',
      pointHoverBorderWidth: 2,
      fill: true,
      shadowBlur: 10,
      shadowColor: 'rgba(168, 85, 247, 0.5)',
    }
  ]
}))

// Memoize chartOptions to prevent recreation
const chartOptions = computed(() => ({
  responsive: true,
  maintainAspectRatio: false,
  animation: {
    duration: 300,
    easing: 'easeOutQuart'
  },
  scales: {
    y: {
      min: -1,
      max: 0,
      grid: {
        color: 'rgba(255, 255, 255, 0.03)',
        drawBorder: false
      },
      ticks: {
        color: '#4a4a4e',
        font: {
          size: 9,
          family: 'JetBrains Mono, Inter',
          weight: 'bold'
        },
        padding: 10,
        callback: (value) => Math.abs(value).toFixed(1)
      }
    },
    x: {
      grid: {
        display: false
      },
      ticks: {
        display: !props.compact,
        color: '#4a4a4e',
        font: {
          size: 9,
          family: 'JetBrains Mono, Inter'
        },
        maxRotation: 0,
        autoSkip: true,
        maxTicksLimit: 8
      }
    }
  },
  plugins: {
    legend: {
      display: false
    },
    tooltip: {
      backgroundColor: 'rgba(10, 10, 12, 0.95)',
      titleColor: '#a855f7',
      titleFont: {
        size: 11,
        weight: 'bold'
      },
      bodyColor: '#e1e1e3',
      bodyFont: {
        size: 10
      },
      borderColor: 'rgba(168, 85, 247, 0.2)',
      borderWidth: 1,
      padding: 12,
      cornerRadius: 0,
      displayColors: false,
      callbacks: {
        label: (context) => `THREAT SCORE: ${(Math.abs(context.raw) * 100).toFixed(2)}%`
      }
    }
  },
  interaction: {
    intersect: false,
    mode: 'index'
  }
}))
</script>
