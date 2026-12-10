# Domino Arena

A browser-based Dominoes game built with React, TypeScript, and Vite. Play a turn-based match against a computer opponent through a custom game interface, with a Python/Flask API handling the game rules and state.

## Features

- Interactive Dominoes table with a player hand, computer hand, board, and boneyard.
- Human vs. computer turn flow.
- Select a tile and play it on the left or right end of the board.
- Draw tiles and pass when the draw pile is empty.
- Game-state updates and winner display.
- Sound effects for game interactions.
- Responsive component-based interface and centralized state management with Zustand.

## Tech Stack

**Frontend**
- React 19
- TypeScript
- Vite
- Tailwind CSS 4
- Material UI
- Zustand
- Framer Motion
- Lucide React

**Backend**
- Python
- Flask
- Flask-CORS
- Game logic shared with the parent Python project

## Project Structure

```text
domino-arena/
├── public/
├── src/
│   ├── Components/       # Header, game board, hands, controls, tiles, winner modal
│   ├── Store/            # Zustand game store
│   ├── Types/            # TypeScript game and tile types
│   ├── Utils/            # Sound utilities
│   ├── services/         # Flask API requests
│   ├── assets/           # Logos, images, and sound effects
│   ├── App.tsx
│   └── main.tsx
├── index.html
├── package.json
├── vite.config.ts
└── vercel.json
```

The Flask API lives in the parent repository at `Api.py`; the shared Python game classes are also in the parent directory.

## Run Locally

### 1. Start the Python API

From the repository root (one level above `domino-arena`):

```bash
python -m venv .venv
```

Activate the virtual environment:

**Windows**
```bash
.venv\Scripts\activate
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install the Python dependencies and start the API:

```bash
pip install -r requirements.txt
python Api.py
```

The API runs at `http://127.0.0.1:5000`.

### 2. Start the React frontend

Open another terminal:

```bash
cd domino-arena
npm install
npm run dev
```

Vite prints the local development URL (usually `http://localhost:5173`).

## Environment Variables

The frontend reads the backend base URL from `VITE_API_URL`.

Create a `.env` file inside `domino-arena`:

```env
VITE_API_URL=http://127.0.0.1:5000
```

If this variable is not set, the frontend uses `http://127.0.0.1:5000` for local development.

For a deployed frontend, set `VITE_API_URL` in the Vercel project environment variables to the public URL of your deployed Flask API. The API must allow requests from your Vercel domain through CORS.

## Deploy the Frontend to Vercel

This folder is the Vite frontend project.

1. Import the GitHub repository into Vercel.
2. Set **Root Directory** to `domino-arena`.
3. Keep the framework preset as **Vite**.
4. Use the following build settings:
   - Build Command: `npm run build`
   - Output Directory: `dist`
   - Install Command: `npm install`
5. Add `VITE_API_URL` with the public URL of the deployed Flask API.
6. Deploy.

The included `vercel.json` contains the Vite build and output settings.

> **Backend deployment note:** Vercel configuration in this folder deploys the React frontend only. The Flask API is a separate service and must be deployed to a Python-compatible host. The current API keeps game state in a process-level `Game` instance, so it needs a session-aware backend design before supporting multiple independent players reliably in production.

## Available Scripts

| Command | Description |
| --- | --- |
| `npm run dev` | Start the Vite development server |
| `npm run build` | Type-check and build the production frontend |
| `npm run preview` | Preview the production build locally |
| `npm run lint` | Run ESLint |

## Game API

The frontend communicates with these Flask endpoints:

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `POST` | `/start` | Start a new game |
| `GET` | `/state` | Retrieve the current game state |
| `POST` | `/play` | Play a selected tile on either side |
| `POST` | `/computer` | Execute the computer's turn |
| `POST` | `/draw` | Draw a tile |
| `POST` | `/pass` | Pass when no tiles remain to draw |

---

Built with React, TypeScript, and Python.
