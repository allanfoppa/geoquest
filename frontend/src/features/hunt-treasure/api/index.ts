import type { HuntResult, LatLng, Treasure } from "../types";

const API_URL = import.meta.env.VITE_API_URL ?? "http://localhost:8000";

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_URL}${path}`, {
    headers: { "Content-Type": "application/json" },
    ...init,
  });
  if (!response.ok) {
    throw new Error(`Request to ${path} failed: ${response.status}`);
  }
  return response.json() as Promise<T>;
}

export function listTreasures(): Promise<Treasure[]> {
  return request<Treasure[]>("/treasures/");
}

export function huntNearest(position: LatLng): Promise<HuntResult> {
  return request<HuntResult>("/treasures/hunt", {
    method: "POST",
    body: JSON.stringify(position),
  });
}
