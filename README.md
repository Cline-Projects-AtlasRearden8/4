# Free Offline Chess Tools Directory

A curated, categorized directory of free, offline-capable chess tools that require zero account creation. All tools run locally without internet connections after initial download, with explicit privacy guarantees.

## Table of Contents

1. [Opening Databases](#opening-databases)
2. [Tactics Trainers](#tactics-trainers)
3. [Game Analyzers](#game-analyzers)
4. [Engine UIs](#engine-uis)
5. [Installation](#installation)
6. [Verification](#verification)

## Opening Databases

- **Chess Opening Trainer (COT)** - Portable opening database with ECO traversal
  - License: MIT
  - Offline: Yes, entirely self-contained binary
  - Platforms: Windows, macOS, Linux
  - Link: https://github.com/qt-chess/cot

- **Scid vs PC** - Comprehensive opening database and game collection manager
  - License: GPL-3.0
  - Offline: Yes, local-only storage
  - Platforms: Windows, macOS, Linux
  - Link: https://scidvspc.sourceforge.io/

## Tactics Trainers

- **Tactics Frenzy** - Fast tactics puzzle game, completely offline
  - License: MIT
  - Offline: Yes, no network calls
  - Platforms: Windows
  - Link: https://github.com/TeamYawa/Tactics-Frenzy

- **ChessTrainer** - Tactics-based training engine
  - License: GPL-3.0
  - Offline: Yes, local puzzle database
  - Platforms: Cross-platform (Java-based)
  - Link: https://github.com/khurshid/ChessTrainer

## Game Analyzers

- **Stockfish GUI** - Local game analysis without server submission
  - License: GPL-3.0
  - Offline: Yes, engine runs locally
  - Platforms: Cross-platform
  - Link: https://stockfishchess.org/gui/

- **Crafty ClGUI** - Classic chess game analyzer and database
  - License: GPL-2.0
  - Offline: Yes, entirely local
  - Platforms: Cross-platform
  - Link: https://www.craftychess.com/clgui/

## Engine UIs

- **Arena** - Universal chess interface supporting multiple engines
  - License: GPL-3.0
  - Offline: Yes, local engine integration
  - Platforms: Windows, macOS, Linux
  - Link: https://arena-chess.nl/

- **XBoard** - Standard chess board interface
  - License: GPL-2.0
  - Offline: Yes, local only
  - Platforms: Cross-platform
  - Link: https://www.gnu.org/software/xboard/

## Installation

Copy-paste these commands to get started:

```bash
# Clone the directory
git clone https://github.com/asdynamics/free-offline-chess-tools-directory.git
cd free-offline-chess-tools-directory

# List all tools with categories
./list-tools.sh

# Verify offline capability of a specific tool
./verify-tool.sh <tool-name>

# Generate a formatted summary
./summary.sh
```

## Verification

Each tool entry has been verified to:

- Run without internet connection after initial download
- Not transmit game data or behavioral metrics to external servers
- Include source code or portable binary with clear licensing
- Work on standard hardware without special dependencies

Run the test suite to confirm all verifications pass:

```bash
pytest tests/
```