import { useHuntStore } from "../model/useHuntStore";
import { useTreasuresStore } from "../model/useTreasuresStore";
import { TEMPERATURE_INFO } from "../utils/constants";
import { formatDistance } from "../utils/formatters";

export function StatusOverlay() {
  const listTreasures = useTreasuresStore((state) => state.treasures.length === 0);
  const result = useHuntStore((state) => state.result);
  const info = result ? TEMPERATURE_INFO[result.temperature] : null;

  return (
    <div className={`status-float ${info ? info.className : ""}`}>
      <span className="status-emoji">{info ? info.emoji : "🗺️"}</span>
      <div className="status-text">
        {listTreasures ? (
          <span>Sem tesouros disponíveis, faça isso</span>
        ) : (
          <>
            <span>{info ? info.label : "Clique no mapa para começar"}</span>
            {result && <span className="status-distance">{formatDistance(result.distance_meters)} de distância</span>}
          </>
        )}
      </div>
    </div>
  );
}