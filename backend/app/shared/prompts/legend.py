def build_legend_prompt(treasure_name: str, biome: str) -> str:
    """Build a two-sentence, playful treasure-hunt legend prompt."""
    
    prompt = (
        f"Write a two-sentence, playful treasure-hunt legend for a treasure "
        f"called '{treasure_name}' hidden in a {biome} biome."
    )

    return prompt