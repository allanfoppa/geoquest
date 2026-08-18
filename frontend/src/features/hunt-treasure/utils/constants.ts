import type { HuntResult, TemperatureInfo } from "../types";

export const TEMPERATURE_INFO: Record<HuntResult["temperature"], TemperatureInfo> = {
  freezing: { emoji: "🥶", label: "Gelado! Tenta outro lugar.", className: "freezing" },
  cold: { emoji: "❄️", label: "Frio... continue procurando.", className: "cold" },
  warm: { emoji: "🔥", label: "Esquentando!", className: "warm" },
  hot: { emoji: "🌋", label: "Muito quente! Tá pertinho!", className: "hot" },
  "found!": { emoji: "🏆", label: "Você encontrou o tesouro!", className: "found" },
};

export const MAP_THEMES = {
  dark: "https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png",
  light: "https://{s}.basemaps.cartocdn.com/light_all/{z}/{x}/{y}{r}.png",
  classic: "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
} as const;