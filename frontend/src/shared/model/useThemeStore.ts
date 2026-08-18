import { create } from "zustand";
import type { Theme } from "../types";

interface ThemeStoreState {
  theme: Theme;
  
  // Actions
  toggleTheme: () => void;
}

export const useThemeStore = create<ThemeStoreState>((set, _get) => ({
  result: null,
  error: null,
  attempts: 0,
  treasuresFound: 0,
  clickedPosition: null,
  theme: "classic",

  toggleTheme: () => {
    set((state) => ({
      theme: state.theme === "classic" 
        ? "dark" 
        : state.theme === "dark" 
        ? "light" 
        : "classic"
    }));
  }
}));