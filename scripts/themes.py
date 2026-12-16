"""Colour themes for the profile. The rotation workflow picks one by month."""

THEMES = {
    "saffron-dusk": {
        "name": "Saffron Dusk",
        "bg1": "#1E1129",   # deep plum (top)
        "bg2": "#3A1F4A",   # lighter plum (bottom)
        "primary": "#F59E0B",  # amber
        "accent": "#FB7185",   # coral
        "text": "#FFF7ED",     # warm cream
        "muted": "#F5C98B",    # soft sand
        "wave1": "#4A2A5C",
        "wave2": "#5E3470",
    },
    "midnight-indigo": {
        "name": "Midnight Indigo",
        "bg1": "#0B1021",
        "bg2": "#1A1F4A",
        "primary": "#6C63FF",
        "accent": "#22D3EE",
        "text": "#EEF2FF",
        "muted": "#A5B4FC",
        "wave1": "#232A63",
        "wave2": "#2E3680",
    },
    "forest-mint": {
        "name": "Forest Mint",
        "bg1": "#0B1F1A",
        "bg2": "#143A31",
        "primary": "#34D399",
        "accent": "#FCD34D",
        "text": "#F5F0E6",
        "muted": "#A7F3D0",
        "wave1": "#1A4A3E",
        "wave2": "#22594B",
    },
    "github-green": {
        "name": "GitHub Green",
        "bg1": "#0D1117",   # GitHub's page background
        "bg2": "#161B22",   # GitHub's card background
        "primary": "#39D353",  # brightest contribution green
        "accent": "#4493F8",   # GitHub link blue
        "text": "#E6EDF3",
        "muted": "#9BE9A8",
        "wave1": "#0E4429",
        "wave2": "#006D32",
        # exact contribution-calendar colours, used by the activity grid
        "dots_dark": ["#161B22", "#0E4429", "#006D32", "#26A641", "#39D353"],
        "dots_light": ["#EBEDF0", "#9BE9A8", "#40C463", "#30A14E", "#216E39"],
    },
}

# The profile always uses PERMANENT_THEME. The other themes stay here so they
# can be used again: set PERMANENT_THEME to another key, or set it to None to
# go back to rotating through ROTATION every HOURS_PER_THEME hours (then also
# switch the schedule back on in .github/workflows/rotate-theme.yml).
PERMANENT_THEME = "github-green"
ROTATION = ["saffron-dusk", "midnight-indigo", "forest-mint", "github-green"]
HOURS_PER_THEME = 4
