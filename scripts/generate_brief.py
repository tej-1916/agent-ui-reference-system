#!/usr/bin/env python3
import argparse
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "design-system" / "site-archetypes.json"

DIRECTIONS = [
    ("technical editorial", ["precise", "calm", "evidence-led"]),
    ("industrial utility", ["direct", "dense", "durable"]),
    ("warm systems", ["human", "structured", "quiet"]),
    ("high-contrast publication", ["bold", "legible", "rhythmic"]),
    ("spatial laboratory", ["experimental", "ordered", "tactile"]),
    ("minimal instrument", ["focused", "fast", "controlled"]),
    ("public infrastructure", ["trustworthy", "clear", "inclusive"]),
    ("cinematic demonstration", ["immersive", "focused", "progressive"])
]

NAVIGATION = [
    "compact top navigation with task-oriented labels",
    "left rail navigation",
    "split navigation with contextual secondary controls",
    "minimal logo/action bar plus in-page contents",
    "command/search-led navigation"
]

HEROES = [
    "product demonstration first, explanation second",
    "editorial statement with annotated evidence",
    "split-screen problem and live workflow",
    "dense overview with immediate actions",
    "full-width visual field with a narrow reading column"
]

GRID = [
    "12-column asymmetric grid",
    "6-column dense grid",
    "single reading column interrupted by full-bleed evidence",
    "two-track text/demo grid",
    "masonry-like editorial grid with controlled spans"
]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--product", required=True)
    parser.add_argument("--audience", required=True)
    parser.add_argument("--goal", required=True)
    parser.add_argument("--seed", type=int, default=None)
    parser.add_argument("--output", default=str(ROOT / "CURRENT-BRIEF.md"))
    args = parser.parse_args()

    rng = random.Random(args.seed)
    data = json.loads(DATA.read_text())
    archetype = rng.choice(data["archetypes"])
    direction, adjectives = rng.choice(DIRECTIONS)
    variation = rng.sample(data["variation_dimensions"], 5)

    density = "compact" if "operations" in args.product.lower() else rng.choice(
        ["compact", "balanced", "generous with dense evidence"]
    )

    brief = f"""# Current Design Brief

## Product
{args.product}

## Audience
{args.audience}

## Primary conversion
{args.goal}

## Selected archetype
**{archetype['name']}**

Composition: {archetype['composition']}

Avoid: {", ".join(archetype['avoid'])}

## Visual direction
**{direction}**

Adjectives: {", ".join(adjectives)}

Deliberate tension: credible and operational, but not visually sterile.

## Structural choices
- Navigation: {rng.choice(NAVIGATION)}
- Opening composition: {rng.choice(HEROES)}
- Grid: {rng.choice(GRID)}
- Density: {density}
- Motion: use motion for state change, causality, and orientation only.

## Required variation dimensions
{chr(10).join(f"- {item}" for item in variation)}

## Reference requirements
Choose separate references for:
1. information architecture
2. typography
3. interaction
4. optional visual mood

No single reference may control the entire design.

## Forbidden defaults
- centered generic SaaS hero
- purple gradient blobs
- automatic three-card feature row
- fake logos, statistics, testimonials, or dashboards
- one border radius on every surface
- decorative animation without user meaning

## Required states
Determine and implement the relevant loading, empty, error, success, disabled, focus, validation, responsive, and reduced-motion states.

## Verification
Render at 390, 768, 1280, and 1440 pixels. Use `docs/visual-qa.md`, then fix the three weakest scores.
"""
    Path(args.output).write_text(brief)
    print(f"Wrote {args.output}")

if __name__ == "__main__":
    main()
