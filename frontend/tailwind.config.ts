import type { Config } from "tailwindcss";

export default {
  content: [
    "./src/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        glass: "rgba(255, 255, 255, 0.05)",
      },
      backdropBlur: {
        xs: "2px",
        sm: "4px",
        md: "8px",
        lg: "12px",
        xl: "18px",
        "2xl": "24px",
      },
      boxShadow: {
        glass: "0 4px 30px rgba(0,0,0,0.6)",
      },
      borderRadius: {
        xl: "1rem",
        "2xl": "1.5rem",
        "3xl": "2rem",
      },
      backgroundImage: {
        "rad-blue":
          "linear-gradient(to bottom right, rgb(2,6,23), rgb(3,14,51), rgb(4,28,71))",
      },
    },
  },
  plugins: [],
} satisfies Config;
