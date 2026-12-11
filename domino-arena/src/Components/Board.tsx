import Button from '@mui/material/Button';
import DominoTiles from './DominoTiles';
import { ArrowLeft, ArrowRight } from 'lucide-react';
import { useGameStore } from '../Store/gameStore';
import { playTile } from '../services/gameApi';
import { playRandomSound } from '../Utils/sound';

const Board = () => {


    const board = useGameStore(
        (state) => state.board
    )

    const selectedTileId = useGameStore(
        (state) => state.selectedTileId
    )

    const currentTurn = useGameStore(
        (state) => state.currentTurn
    )

    const gameOver = useGameStore(
        (state) => state.gameOver
    )

    const setGameState = useGameStore(
        (state) => state.setGameState
    )

    const handlePlay = async (side: "left" | "right") => {
        if (!selectedTileId || currentTurn !== 'human' || gameOver) { return }

        try {
            const data = await playTile(selectedTileId, side)
            if (data.board.length > board.length) {
                playRandomSound();
            }
            setGameState(data)
        } catch (error) {
            console.log(error);
        }
    }



    return (
        <div className='!border-2 !border-[var(--warm-gold)] !p-3 !mx-auto !w-[98%] rounded-2xl'>
            <h1 className='text-center text-xl text-[var(--light-gold)]/40 font-bold tracking-[7px] '>DOMINO</h1>
            <div className='flex gap-x-0 gap-y-5 justify-center flex-wrap !mt-3'>
                {board.map((tile, index) => (
                    <DominoTiles
                        key={tile.id}
                        left={tile.left}
                        right={tile.right}
                        selected={index === 0 || index === board.length - 1}
                        orientation='horizontal'
                    />
                ))}
            </div>
            <div className='w-full flex justify-around !mt-10'>
                <Button className='!text-[var(--warm-gold)] border !border-2 !border-[var(--warm-gold)] ' variant="outlined" size='small'
                    disabled={
                        selectedTileId === null ||
                        currentTurn !== 'human' ||
                        gameOver
                    }
                    onClick={() => handlePlay('left')}
                > <ArrowLeft className='!mr-1' size={15} /> left</Button>
                <Button
                    disabled={
                        selectedTileId === null ||
                        currentTurn !== 'human' ||
                        gameOver
                    }
                    onClick={() => handlePlay('right')}

                    className='!text-[var(--warm-gold)] border !border-2 !border-[var(--warm-gold)] ' variant="outlined" size='small'>right <ArrowRight className='!mr-1' size={15} /></Button>
            </div>
        </div>
    )
}

export default Board