export interface Treasure {
  id: number;
  name: string;
  biome: string;
  found: boolean;
  latitude: number;
  longitude: number;
}

export interface HuntResult {
  treasure_id: number;
  name: string;
  distance_meters: number;
  temperature: "freezing" | "cold" | "warm" | "hot" | "found!";
  detail: string;
}

export interface LatLng {
  latitude: number;
  longitude: number;
}

export interface TemperatureInfo {
  emoji: string;
  label: string;
  className: string;
}