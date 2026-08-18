import { create } from "zustand";
import { listTreasures } from "../api";
import type { Treasure } from "../types";

interface TreasuresStoreState {
  error: string | null;
  treasures: Treasure[];
}

export const useTreasuresStore = create<TreasuresStoreState>((set, _get) => ({
  treasures: [],
  error: null,

  listTreasures: async () => {
    try {
      const treasures = await listTreasures();
      set({ treasures });
    } catch (error) {
      set({ error: "Não consegui buscar os tesouros... tente novamente mais tarde" });
    }
  },
}));