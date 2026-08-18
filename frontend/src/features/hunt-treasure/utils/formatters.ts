export function formatDistance(meters: number): string {
  if (meters < 1000) {
    return `${Math.round(meters)}m`;
  }

  const kilometers = meters / 1000;
  
  const formattedKm = new Intl.NumberFormat("pt-BR", {
    maximumFractionDigits: 1,
  }).format(kilometers);

  return `${formattedKm} km`;
}