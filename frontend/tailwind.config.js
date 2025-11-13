/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {},
  },
  plugins: [],
  // Importante: desabilitar preflight para não conflitar com PrimeVue
  corePlugins: {
    preflight: false,
  },
  // Garantir que Tailwind não sobrescreva estilos do PrimeVue
  important: false,
}
