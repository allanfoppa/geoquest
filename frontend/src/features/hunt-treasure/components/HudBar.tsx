import { useHuntStore } from "../model/useHuntStore";

export function HudBar() {
  const attempts = useHuntStore((state) => state.attempts);
  const treasuresFound = useHuntStore((state) => state.treasuresFound);

  return (
    <div className="hud-bar">
      <span className="hud-pill">
        <span className="hud-emoji">🎯</span> {attempts} tentativas
      </span>
      <span className="hud-pill">
        <span className="hud-emoji">🏆</span> {treasuresFound} achados
      </span>
    </div>
  );
}