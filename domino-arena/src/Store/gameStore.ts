import { create } from "zustand";
import type { GameState } from "../Types/game";

type GameStore = GameState & {
    selectedTileId: string | null;
    setSelectedTile: (id: string | null) => void;
    setGameState: (data: GameState) => void;
}
export const useGameStore = create<GameStore>()((set) => ({
    playerHand: [],
    computerCount: 0,
    board: [],
    boneyardCount: 0,
    currentTurn: 'human',
    gameOver: false,
    winner: null,
    selectedTileId: null,
    setSelectedTile: (id) => set({
        selectedTileId: id
    }),
    setGameState: (data) => set({
        ...data,
        selectedTileId: null
    }),
}))