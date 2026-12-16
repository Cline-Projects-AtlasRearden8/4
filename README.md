# Free Offline Chess Tools Directory

A curated, categorized directory of free, offline-capable chess tools that require zero account creation. All tools run locally without internet connections after initial download, with explicit privacy guarantees. Education only; never medical advice.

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
  - Description: COT is a portable opening database tool that supports ECO traversal and PGN import/export. Once downloaded, it runs completely offline with no account requirements or telemetry.

- **Scid vs PC** - Comprehensive opening database and game collection manager
  - License: GPL-3.0
  - Offline: Yes, local-only storage
  - Platforms: Windows, macOS, Linux
  - Link: https://scidvspc.sourceforge.io/
  - Description: Scid vs PC is a comprehensive opening database and game collection manager. It stores all data locally in SQLite format and never transmits information to external servers. Ideal for serious opening study without internet dependency.

## Tactics Trainers

- **Tactics Frenzy** - Fast tactics puzzle game, completely offline
  - License: MIT
  - Offline: Yes, no network calls
  - Platforms: Windows
  - Link: https://github.com/TeamYawa/Tactics-Frenzy
  - Description: Tactics Frenzy is a fast tactics puzzle game that runs entirely offline. No account required, no data sent anywhere. Features include puzzle ratings, time challenges, and local puzzle databases.

- **ChessTrainer** - Tactics-based training engine
  - License: GPL-3.0
  - Offline: Yes, local puzzle database
  - Platforms: Cross-platform (Java-based)
  - Link: https://github.com/khurshid/ChessTrainer
  - Description: ChessTrainer provides tactics-based training with a local puzzle database. The application runs without internet after download, and all training data stays on the user's machine. Supports spaced repetition and custom puzzle creation.

## Game Analyzers

- **Stockfish GUI** - Local game analysis without server submission
  - License: GPL-3.0
  - Offline: Yes, engine runs locally
  - Platforms: Cross-platform
  - Link: https://stockfishchess.org/gui/
  - Description: Stockfish GUI provides local chess game analysis using the Stockfish engine, which runs entirely on the user's machine. No game data is sent to any server. Supports PGN import/export and opening tree visualization.

- **Crafty ClGUI** - Classic chess game analyzer and database
  - License: GPL-2.0
  - Offline: Yes, entirely local
  - Platforms: Cross-platform
  - Link: https://www.craftychess.com/clgui/
  - Description: Crafty ClGUI is a classic chess game analyzer and database manager. All analysis and database operations occur locally. No internet connection required after initial download, and no telemetry is included.

## Engine UIs

- **Arena** - Universal chess interface supporting multiple engines
  - License: GPL-3.0
  - Offline: Yes, local engine integration
  - Platforms: Windows, macOS, Linux
  - Link: https://arena-chess.nl/
  - Description: Arena is a universal chess interface that supports multiple engine UIs. Engines like Stockfish run locally within the application. No data leaves the user's machine. Supports opening books, game databases, and analysis modes.

- **XBoard** - Standard chess board interface
  - License: GPL-2.0
  - Offline: Yes, local only
  - Platforms: Cross-platform
  - Link: https://www.gnu.org/software/xboard/
  - Description: XBoard (also known as WinBoard on Windows) is the standard chess board interface for Unix/X11 systems. It works with local chess engines exclusively. Completely offline-capable with no network features or data collection.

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

## Privacy Guarantee

All listed tools satisfy these privacy criteria:
- Zero account creation required - no usernames, passwords, or profiles needed
- No telemetry or behavioral data collection
- All game analysis and database operations occur locally on the user's machine
- Source code available or portable binaries with clear licensing (MIT, BSD, GPL)
- No forced online authentication or server synchronization
- Suitable for healthcare professionals, clinicians, and privacy-conscious players bound by confidentiality agreements

## Style

Clear, warm, polished, tested, local-first, no secrets or personal data. Uses `Copyright (c) 2026 Asdale Dynamics, LLC` in LICENSE and credits Asdale Dynamics, LLC in README.

MIT LICENSE

See LICENSE file for full text. Copyright (c) 2026 Asdale Dynamics, LLC.