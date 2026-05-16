# A&S Healthcare Deflator Critique

Empirical critique of Auten & Splinter (2024) JPE 132(7) bottom-50% real income series,
arguing that their single-PCE-deflator choice dissolves ~5–8 pp of B50 1988–2019 real
growth when replaced with group-specific healthcare-aware deflators.

**For AI sessions, read `CLAUDE.md` first.**

## Quick start

```bash
make data    # extract sources, build deflators, save pickles
make charts  # build all 4 publication charts
make test    # run regression locks on verified values
```

## Repository layout

```
├── CLAUDE.md              # Project index. Read first.
├── NEXT_SESSIONS.md       # Defined next work units (Session A, B, C).
├── docs/
│   ├── decisions/         # ADRs (one file per methodology decision)
│   ├── critiques/         # Open and resolved critiques
│   ├── ANCHOR_AUDIT.md    # Tier classification of every model constant
│   ├── DATA_SOURCES.md    # Source paths, series codes, URLs
│   └── STYLE_GUIDE.md     # Chart styling rules
├── src/                   # Build code
├── tests/                 # Regression tests
├── data/raw/              # Source files (gitignored)
├── data/processed/        # Pickles (gitignored)
└── archive/               # Legacy V5/V6 transfer files (do not edit)
```

## Author

Michael — empirical critique for Capitalisn't podcast (McLean / Zingales).
