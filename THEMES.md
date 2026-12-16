# Profile themes

The profile uses **GitHub Green** permanently. Three more themes are kept in
`scripts/themes.py` for later use:

| Key | Name | Colours |
|---|---|---|
| `github-green` | GitHub Green (current) | `#0D1117` background, greens `#0E4429` `#006D32` `#26A641` `#39D353`, blue `#4493F8` |
| `saffron-dusk` | Saffron Dusk | plum `#1E1129`, amber `#F59E0B`, coral `#FB7185` |
| `midnight-indigo` | Midnight Indigo | navy `#0B1021`, indigo `#6C63FF`, cyan `#22D3EE` |
| `forest-mint` | Forest Mint | dark green `#0B1F1A`, mint `#34D399`, yellow `#FCD34D` |

**Switch to another theme:** in `scripts/themes.py`, change
`PERMANENT_THEME = "github-green"` to one of the keys above and commit. The
"Rebuild profile theme" workflow redraws everything.

**Rotate through all of them again:** set `PERMANENT_THEME = None` and turn the
schedule back on in `.github/workflows/rotate-theme.yml` (the steps are in the
comment at the top of that file).
