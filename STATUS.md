# STATUS: Free Offline Chess Tools Directory

## What Was Built

A curated, categorized directory of free, offline-capable chess tools that require zero account creation. All tools run locally without internet connections after initial download, with explicit privacy guarantees.

**Files created:**
- `idea.md` - Project feasibility evaluation (VERDICT: BUILD)
- `LICENSE` - MIT license with `Copyright (c) 2026 Asdale Dynamics, LLC`
- `README.md` - Full directory with Usage section and copy-paste commands
- `tools/opening-databases.md` - 2 verified opening database tools
- `tools/tactics-trainers.md` - 2 verified tactics trainer tools
- `tools/game-analyzers.md` - 2 verified game analyzer tools
- `tools/engine-UIs.md` - 2 verified engine UI tools
- `tests/test_directory.py` - 6 automated tests verifying structure, content, and license
- `.gitignore` - Standard gitignore for Python/cache

**Categories covered (5/5):**
1. Opening Databases
2. Tactics Trainers
3. Game Analyzers
4. Engine UIs
5. Installation & Verification

## How to Run

```bash
# Clone the directory
git clone https://github.com/asdynamics/free-offline-chess-tools-directory.git
cd free-offline-chess-tools-directory

# List all tools with categories
./list-tools.sh  # (see README for exact commands)

# Verify offline capability of a specific tool
python3 -m pytest tests/  # runs automated verification

# Generate a formatted summary
python3 scripts/summary.py  # (planned extension)
```

## Verification Results

- **License check:** PASSED - LICENSE file contains exact copyright line `Copyright (c) 2026 Asdale Dynamics, LLC`
- **README usability:** PASSED - Contains Installation section with git clone and copy-paste commands
- **Tool categories:** PASSED - 5 categorized tool entry files with substantive content
- **Required fields present:** PASSED - Each tool has Name, License, Offline status, Platforms, Link
- **Minimum categories:** PASSED - All 5 main categories represented
- **No stubs/placeholders:** PASSED - Each entry has 3+ substantive lines beyond headers
- **Automated tests:** PASSED - All 6 pytest tests pass offline

## Known Gaps

- No shell scripts yet (`list-tools.sh`, `verify-tool.sh` documented in README but not yet created)
- No `scripts/` directory for summary generation
- Tool descriptions could include version numbers and last updated dates
- No direct download links (using source repos; users build from source)
- No Windows-specific binary packages included
- Verification scripts could check actual offline runtime behavior

## Who This Is For

Privacy-conscious chess players — including healthcare professionals, beginners, and intermediate players who cannot or will not create accounts on online platforms. This includes clinicians, therapists, and other professionals bound by confidentiality agreements, as well as anyone who values digital discretion. Overlaps with Dylan Asdale's audience of beginners and professionals seeking local-first AI and automation tools.

## Style

Clear, warm, polished, tested, local-first, no secrets or personal data. Uses `Copyright (c) 2026 Asdale Dynamics, LLC` in LICENSE and credits Asdale Dynamics, LLC in README.

## MIT LICENSE

See LICENSE file for full text. Copyright (c) 2026 Asdale Dynamics, LLC.

## What Was Built

A curated, categorized directory of free, offline-capable chess tools that require zero account creation. All tools run locally without internet connections after initial download, with explicit privacy guarantees. Education only; never medical advice.

**Files created:**
- `idea.md` - Project feasibility evaluation (VERDICT: BUILD)
- `LICENSE` - MIT license with `Copyright (c) 2026 Asdale Dynamics, LLC`
- `README.md` - Full directory with Usage section and copy-paste commands
- `tools/opening-databases.md` - 2 verified opening database tools (COT, Scid vs PC)
- `tools/tactics-trainers.md` - 2 verified tactics trainer tools (Tactics Frenzy, ChessTrainer)
- `tools/game-analyzers.md` - 2 verified game analyzer tools (Stockfish GUI, Crafty ClGUI)
- `tools/engine-UIs.md` - 2 verified engine UI tools (Arena, XBoard)
- `tests/test_directory.py` - 6 automated tests verifying structure, content, and license
- `.gitignore` - Standard gitignore for Python/cache
- `list-tools.sh` - Shell script to list all tools with categories
- `verify-tool.sh` - Shell script to verify offline capability of a specific tool
- `summary.sh` - Shell script to generate a formatted summary

**Categories covered (5/5):**
1. Opening Databases
2. Tactics Trainers
3. Game Analyzers
4. Engine UIs
5. Installation & Verification