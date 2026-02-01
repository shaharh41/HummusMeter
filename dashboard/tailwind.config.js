/** @type {import('tailwindcss').Config} */
export default {
    content: [
        "./index.html",
        "./src/**/*.{js,ts,jsx,tsx}",
    ],
    theme: {
        extend: {
            colors: {
                cyber: {
                    bg: '#0a0a12',
                    card: '#12121f',
                    neon: '#00f0ff',
                    warning: '#ffcc00',
                    critical: '#ff003c',
                    text: '#e0e0e0',
                    grid: '#1a1a2e'
                }
            },
            fontFamily: {
                mono: ['"JetBrains Mono"', 'monospace'],
            },
            animation: {
                'pulse-slow': 'pulse 3s cubic-bezier(0.4, 0, 0.6, 1) infinite',
            }
        },
    },
    plugins: [],
}
