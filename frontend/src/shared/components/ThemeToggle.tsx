import { useThemeStore } from "../model/useThemeStore";

export function ThemeToggle() {
const theme = useThemeStore((state) => state.theme);
  const toggleTheme = useThemeStore((state) => state.toggleTheme);

  // Indica qual o próximo modo na fila com base no padrão atual
  const getNextThemeLabel = () => {
    if (theme === "classic") return "Dark";
    if (theme === "dark") return "Light";
    return "Classic";
  };

  return (
    <button className="theme-toggle-btn" onClick={toggleTheme}>
      Switch to {getNextThemeLabel()} Mode
    </button>
  );
}