import { create } from "zustand";
import { huntNearest } from "../api";
import type { HuntResult, LatLng } from "../types";

interface HuntStoreState {
  result: HuntResult | null;
  error: string | null;
  attempts: number;
  treasuresFound: number;
  clickedPosition: [number, number] | null;
  
  // Actions
  handleGuess: (position: LatLng) => Promise<void>;
  clearError: () => void;
}

export const useHuntStore = create<HuntStoreState>((set, get) => ({
  result: null,
  error: null,
  attempts: 0,
  treasuresFound: 0,
  clickedPosition: null,

  clearError: () => set({ error: null }),

  handleGuess: async (position: LatLng) => {
    set({
      error: null,
      clickedPosition: [position.latitude, position.longitude],
    });

    try {
      const hunt = await huntNearest(position);
      set((state) => ({
        result: hunt,
        attempts: state.attempts + 1,
        treasuresFound: hunt.temperature === "found!" ? state.treasuresFound + 1 : state.treasuresFound,
      }));
    } catch {
      set({ error: "Não consegui buscar o tesouro — confira se o backend está rodando." });
    }
  },
}));