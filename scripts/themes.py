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
}

# Order of rotation: Saffron Dusk is the home theme.
ROTATION = ["saffron-dusk", "midnight-indigo", "forest-mint"]
