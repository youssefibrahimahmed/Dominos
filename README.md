# Dominos

A Dominoes project combining a Python game engine with a browser-based game interface.

## Projects

### Domino Arena — Web Frontend

The `domino-arena/` directory contains the React + TypeScript + Vite frontend. It provides the interactive Dominoes table, player and computer hands, boneyard controls, turn flow, and winner screen.

- **Stack:** React, TypeScript, Vite, Tailwind CSS, Material UI, Zustand, Framer Motion.
- **Run instructions and deployment:** see [domino-arena/README.md](domino-arena/README.md).
- **Vercel:** set the project Root Directory to `domino-arena`.

### Python Game and API

The repository root contains the Python OOP game engine and Flask API used by the web frontend.

- `Api.py` — Flask API endpoints consumed by the frontend.
- `game.py` — game flow, turns, move validation, drawing, scoring, and winner detection.
- `tile_class.py` — domino tile model.
- `DominoSet.py` — generates, shuffles, and deals the double-six tile set.
- `player.py` and `classchild.py` — base player, human player, and computer player.
- `main.py` — terminal-based game runner.
- `requirements.txt` — Python dependencies.

## Local Development

Start the Flask API from the repository root:

```bash
pip install -r requirements.txt
python Api.py
```

Then start the frontend in a second terminal:

```bash
cd domino-arena
npm install
npm run dev
```

The frontend defaults to the API at `http://127.0.0.1:5000`. To use another API address, set `VITE_API_URL` in `domino-arena/.env` (see `domino-arena/.env.example`).

## Deployment

The Vercel configuration inside `domino-arena/` deploys the frontend. The Flask API is a separate service and must be deployed independently; configure `VITE_API_URL` in Vercel to point to its public URL. The current Flask API uses a process-level game instance, so independent concurrent matches require session-aware backend state before production use.
