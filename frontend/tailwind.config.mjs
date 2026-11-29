/** @type {import('tailwindcss').Config} */
export default {
  content: ['./src/**/*.{astro,html,js,jsx,md,mdx,svelte,ts,tsx,vue}'],
  theme: {
    extend: {
      colors: {
        brand: {
          sky: '#0284C7',
          light: '#E0F2FE',
          cyan: '#06B6D4',
          yellow: '#F59E0B',
          sun: '#FBBF24',
          orange: '#F97316',
          coral: '#EF4444',
          mint: '#10B981',
          purple: '#8B5CF6',
          navy: '#0F172A',
        },
        lab: {
          bg: '#F8FBFF',
          surface: '#FFFFFF',
          card: '#FFFFFF',
          border: '#DBEAFE',
          cyan: '#0284C7',
          blue: '#2563EB',
          amber: '#F59E0B',
          emerald: '#10B981',
        },
      },
      fontFamily: {
        sans: ['Nunito', 'Plus Jakarta Sans', 'system-ui', '-apple-system', 'sans-serif'],
        display: ['Fredoka', 'Plus Jakarta Sans', 'system-ui', 'sans-serif'],
        mono: ['JetBrains Mono', 'Fira Code', 'monospace'],
      },
      backgroundImage: {
        'notebook-grid':
          'linear-gradient(to right, rgba(2, 132, 199, 0.06) 1px, transparent 1px), linear-gradient(to bottom, rgba(2, 132, 199, 0.06) 1px, transparent 1px)',
      },
    },
  },
  plugins: [],
};
