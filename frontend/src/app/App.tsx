import { ErrorBanner } from "../features/hunt-treasure/components/ErrorBanner";
import { TreasureMap } from "../features/hunt-treasure/components/TreasureMap";
import "./App.css";

export function App() {
  return (
    <main className="app-shell">
      <ErrorBanner />
      <TreasureMap />
    </main>
  );
}