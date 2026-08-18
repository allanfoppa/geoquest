import { useHuntStore } from "../model/useHuntStore";

export function ErrorBanner() {
  const error = useHuntStore((state) => state.error);

  if (!error) return null;

  return <div className="error-banner">{error}</div>;
}