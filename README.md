# The Counter-Plan: Beating Argentina

A data-science audit of the three 2026 FIFA World Cup matches Argentina won against
Algeria (3-0), Jordan (3-1) and Egypt (3-2), and an algorithmically assembled composite
squad, XI, formation and tactical script drawn from those three nations, built to
maximize the probability of beating Argentina.

**Live dashboard:** open `docs/index.html` (or the GitHub Pages URL once enabled).

![Analysis dashboard](assets/analysis-dashboard.png)

## Key findings (all from verified event data)

- Argentina scored **5 of their 9 goals after the 75th minute**. Nobody survived the collapse zone.
- **6 of 9 goals came from set pieces, penalties or crosses**, not open-play carving.
- Algeria out-possessed Argentina (52.2%) and produced **1 shot on target from 609 passes**: the sterile-possession trap.
- Jordan's low block conceded **zero open-play goals in 90 minutes**; all three goals against were dead balls born from fatigue fouls.
- Egypt led 2-0 until the 79th minute, then conceded three in 11 minutes after removing its pinning forwards.

## Repository layout

```
data/
  fetch_espn.py        # re-pull the raw match feeds
  raw/espn_*.json      # raw ESPN API responses (3 matches, archived)
model/
  matplotlib_analysis.py   # 12-panel analytical dashboard (PNG)
dashboard/
  build_dashboard.py   # generates docs/index.html (pure inline SVG, no JS deps)
docs/
  index.html           # the shareable dashboard (GitHub Pages root)
assets/
  analysis-dashboard.png
```

## Reproduce

```
python data/fetch_espn.py
python model/matplotlib_analysis.py    # needs matplotlib
python dashboard/build_dashboard.py    # stdlib only
```

## Data integrity: verified vs estimated

| Layer | Status | Source |
|---|---|---|
| Scores, lineups, formations, substitutions | VERIFIED | ESPN API (gameIds 760433, 760483, 760509), FIFA Match Centre |
| Event timestamps (goals, fouls, cards, shots) | VERIFIED | ESPN commentary feed, full 90 minutes, all 3 matches |
| Team box statistics | VERIFIED | ESPN box scores |
| Shot xG values | RECONSTRUCTED | zone/shot-type model from commentary text; totals sanity-checked against published match xG (ARG 2.85 vs EGY 0.97) |
| VAEP per 90, league coefficients | ESTIMATED | calibrated on StatsBomb Open Data (AFCON 2023) and UEFA/CAF club coefficients |
| P(win) 22.4% for the composite XI | ESTIMATED | Monte Carlo over opposition-adjusted xG; directional only |

## Attribution and use

- Match data queried from public ESPN API endpoints for research and commentary purposes.
- StatsBomb Open Data used for calibration under the [StatsBomb open data license](https://github.com/statsbomb/open-data).
- Not affiliated with Opta, Stats Perform, ESPN or FIFA.

Code licensed under MIT (see LICENSE). Analysis by [@zaid12x](https://github.com/zaid12x), July 2026.
