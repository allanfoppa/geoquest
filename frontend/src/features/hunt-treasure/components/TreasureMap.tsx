import L from "leaflet";
import { MapContainer, Marker, Popup, TileLayer, useMapEvents } from "react-leaflet";
import { useHuntStore } from "../model/useHuntStore";
import type { LatLng } from "../types";
import { MAP_THEMES } from "../utils/constants";
import { HintText } from "./HintText";
import { HudBar } from "./HudBar";
import { StatusOverlay } from "./StatusOverlay";
import { ThemeToggle } from "../../../shared/components/ThemeToggle";
import { useThemeStore } from "../../../shared/model/useThemeStore";
import { Title } from "./Title";
import { formatDistance } from "../utils/formatters";
import { useTreasuresStore } from "../model/useTreasuresStore";

const treasureIcon = L.divIcon({
  html: '<div class="treasure-marker">🧭</div>',
  className: "",
  iconSize: [40, 40],
  iconAnchor: [20, 20],
});

function ClickListener() {
  const hasTreasures = useTreasuresStore((state) => state.treasures.length > 0);
  const handleGuess = useHuntStore((state) => state.handleGuess);

  useMapEvents({
    click(event) {
      if (!hasTreasures) return; // Prevent guessing if there are no treasures available

      const position: LatLng = { latitude: event.latlng.lat, longitude: event.latlng.lng };
      handleGuess(position);
    },
  });
  return null;
}

export function TreasureMap() {
  const initialCenter: [number, number] = [-30.0, -51.2];
  const theme = useThemeStore((state) => state.theme);
  const result = useHuntStore((state) => state.result);
  const clickedPosition = useHuntStore((state) => state.clickedPosition);

  return (
    <div className="map-frame">
      <header className="map-header">
        <div className="header-center">
          <Title />
          <HudBar />
        </div>
        <div className="header-right">
          <ThemeToggle />
        </div>
      </header>

      <StatusOverlay />
      <HintText />

      <MapContainer
        center={initialCenter}
        zoom={4}
        minZoom={2}
        maxBounds={[
          [-90, -180],
          [90, 180],
        ]}
        maxBoundsViscosity={1.0}
        worldCopyJump={false}
        className="leaflet-map"
      >
        <TileLayer
          attribution={
            theme === "classic"
              ? '&copy; <a href="https://openstreetmap.org/copyright">OpenStreetMap</a> contributors'
              : '&copy; OpenStreetMap contributors &copy; <a href="https://carto.com/attributions">CARTO</a>'
          }
          noWrap
          key={theme}
          url={MAP_THEMES[theme]} // <- Passa a URL direta da constante
          bounds={[
            [-90, -180],
            [90, 180],
          ]}
        />
        <ClickListener />
        {result && clickedPosition && (
          <Marker position={clickedPosition} icon={treasureIcon}>
            <Popup>
              {result.temperature} — {formatDistance(result.distance_meters)} de "{result.name}"
            </Popup>
          </Marker>
        )}
      </MapContainer>
    </div>
  );
}