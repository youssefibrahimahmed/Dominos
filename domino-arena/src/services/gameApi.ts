import type { GameState } from "../Types/game";

const API_URL = (import.meta.env.VITE_API_URL || "http://127.0.0.1:5000").replace(/\/$/, "");

const getGameId = (): string => {

    let gameId = sessionStorage.getItem("gameId");

    if (!gameId) {
        gameId = crypto.randomUUID();
        sessionStorage.setItem("gameId", gameId);
    }

    return gameId;
};

const getHeaders = () => {
    return {
        "Content-Type": "application/json",
        "X-Game-ID": getGameId()
    };
};

export const startGame = async (): Promise<GameState> => {
    const response = await fetch(`${API_URL}/start`, {
        method: "POST", headers: getHeaders()
    })

    if (!response.ok) {
        throw new Error("Failed To Start Game")
    }

    return await response.json();
}

export const playTile = async (
    tileId: string,
    side: 'left' | 'right',
): Promise<GameState> => {
    const response = await fetch(`${API_URL}/play`, {
        method: "POST", headers: getHeaders(),
        body: JSON.stringify({
            tileId,
            side
        })
    });
    const data = await response.json()

    if (!response.ok) {
        throw new Error(data.error)
    }
    return data
}

export const computerTurn = async (): Promise<GameState> => {
    const response = await fetch(`${API_URL}/computer`, {
        method: "POST",
        headers: getHeaders()
    });
    const data = await response.json()

    if (!response.ok) {
        throw new Error(data.error)
    }
    return data
}


export const drawTile = async (): Promise<GameState> => {

    const response = await fetch(`${API_URL}/draw`, {
        method: "POST", headers: getHeaders()
    });

    const data = await response.json();

    if (!response.ok) {
        throw new Error(data.error);
    }

    return data;
};


export const passTurn = async (): Promise<GameState> => {

    const response = await fetch(`${API_URL}/pass`, {
        method: "POST", headers: getHeaders()
    });

    const data = await response.json();

    if (!response.ok) {
        throw new Error(data.error);
    }

    return data;
};


export const getGameState = async (): Promise<GameState> => {

    const response = await fetch(`${API_URL}/state`, {
        method: "GET",
        headers: getHeaders()
    });

    const data = await response.json();

    if (!response.ok) {
        throw new Error(data.error);
    }

    return data;
};