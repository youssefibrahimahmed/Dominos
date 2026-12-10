export type Pip = 0 | 1 | 2 | 3 | 4 | 5 | 6;

export type Tile = {
    id: string;
    left: Pip;
    right: Pip;
}

export type Orientation = "vertical" | "horizontal"
export type Player = 'human'|'computer'

export type GameState = {
    playerHand :Tile[];
    computerCount:number;
    board:Tile[];
    boneyardCount:number;
    currentTurn:Player;
    gameOver:boolean;
    winner:Player|null;
    
}