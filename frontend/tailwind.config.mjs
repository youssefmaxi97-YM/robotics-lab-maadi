/** @type {import('tailwindcss').Config} */
export default {
  content: ['./src/**/*.{astro,html,js,jsx,md,mdx,svelte,ts,tsx,vue}'],
  theme: {
    extend: {
      colors: {
        brand: {
          50: '#EFF6FF',
          100: '#DBEAFE',
          200: '#BFDBFE',
          300: '#93C5FD',
          400: '#60A5FA',
          500: '#3B82F6',
          600: '#2563EB',
          700: '#1D4ED8',
          800: '#1E40AF',
          900: '#1E3A8A',
          950: '#0B192C',
        },
        skyline: {
          50: '#F0F9FF',
          100: '#E0F2FE',
          500: '#0EA5E9',
          600: '#0284C7',
        },
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', '-apple-system', 'sans-serif'],
        display: ['Plus Jakarta Sans', 'Inter', 'system-ui', 'sans-serif'],
        mono: ['JetBrains Mono', 'Fira Code', 'monospace'],
      },
      boxShadow: {
        soft: '0 2px 10px -2px rgba(15, 23, 42, 0.05), 0 8px 24px -6px rgba(37, 99, 235, 0.07)',
        card: '0 1px 3px rgba(15, 23, 42, 0.04), 0 12px 32px -8px rgba(37, 99, 235, 0.08)',
        'card-hover': '0 4px 12px rgba(15, 23, 42, 0.06), 0 20px 40px -12px rgba(37, 99, 235, 0.16)',
        glow: '0 0 0 1px rgba(37, 99, 235, 0.12), 0 12px 32px -8px rgba(37, 99, 235, 0.28)',
      },
    },
  },
  plugins: [],
};
