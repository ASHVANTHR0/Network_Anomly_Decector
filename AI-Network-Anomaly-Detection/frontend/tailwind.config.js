/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        cyber: {
          bg: '#0a0a0c',
          card: '#111114',
          border: '#1f1f23',
          blue: '#00f2ff',
          red: '#ff003c',
          green: '#00ff9d',
          yellow: '#fcee0a',
          gray: '#94949a',
        },
        purple: {
          400: '#a855f7',
          500: '#9333ea',
          600: '#7c3aed',
        },
        pink: {
          400: '#ec4899',
          500: '#db2777',
          600: '#be185d',
        }
      },
      boxShadow: {
        'cyber-blue': '0 0 15px rgba(0, 242, 255, 0.3)',
        'cyber-red': '0 0 15px rgba(255, 0, 60, 0.3)',
        'cyber-green': '0 0 15px rgba(0, 255, 157, 0.3)',
        'purple-glow': '0 0 20px rgba(168, 85, 247, 0.4)',
        'purple-glow-strong': '0 0 40px rgba(168, 85, 247, 0.6)',
        'pink-glow': '0 0 20px rgba(236, 72, 153, 0.4)',
        'pink-glow-strong': '0 0 40px rgba(236, 72, 153, 0.6)',
      },
      animation: {
        'pulse-slow': 'pulse 4s cubic-bezier(0.4, 0, 0.6, 1) infinite',
        'shimmer': 'shimmer 2s linear infinite',
        'float': 'float 3s ease-in-out infinite',
        'glow': 'glow 2s ease-in-out infinite',
        'slide-in': 'slideIn 0.5s ease-out forwards',
      },
      keyframes: {
        shimmer: {
          '0%': { transform: 'translateX(-100%)' },
          '100%': { transform: 'translateX(100%)' },
        },
        float: {
          '0%, 100%': { transform: 'translateY(0px)' },
          '50%': { transform: 'translateY(-10px)' },
        },
        glow: {
          '0%, 100%': { boxShadow: '0 0 20px rgba(168, 85, 247, 0.3)' },
          '50%': { boxShadow: '0 0 40px rgba(168, 85, 247, 0.6)' },
        },
        slideIn: {
          '0%': { opacity: '0', transform: 'translateX(-20px)' },
          '100%': { opacity: '1', transform: 'translateX(0)' },
        },
      },
    },
  },
  plugins: [],
}
