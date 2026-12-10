
import { CheckCircle, Layers, Plus, RotateCcwClock, SkipForward, User } from 'lucide-react';
import layers from '../assets/layers.svg'
import React from 'react'
import { Button } from '@mui/material';
import { useGameStore } from '../Store/gameStore';
import { drawTile, passTurn } from '../services/gameApi';

type GameControl = {
    boneyardCount: number;
    onDraw?: () => void;
    onPass?: () => void;
    canDraw?: boolean;
    canPass?: boolean;
}

const GameControl = ({ onDraw, onPass, canDraw, canPass }: GameControl) => {
    const boneyardCount = useGameStore(
        (state) => state.boneyardCount
    )
    const currentTurn = useGameStore((state) => state.currentTurn)
    const gameOver = useGameStore((state) => state.gameOver)
    const setGameState = useGameStore((state) => state.setGameState)



    const handleDraw = async () => {

        try {

            const data = await drawTile();

            setGameState(data);

        } catch (error) {

            console.error(error);

        }
    };


    const handlePass = async () => {
        try {
            const data = await passTurn();
            setGameState(data)
        } catch (error) {
            console.log(error)
        }
    }
    return (
        <div className='bg-[var(--bg-main)]   flex-col flex gap-4 h-full'>
            <div className='text-center !p-4 items-center !border-2 !border-[var(--warm-gold)] rounded-xl bg-[var(--table-dark)] flex flex-col justify-center'  >
                <h1 className='w-[95%] border-b  !border-[var(--warm-gold)] items-center text-2xl font-semibold !py-2'>Boneyard <Layers className='!text-[var(--warm-gold)] !inline !ml-3' size={30} /></h1>
                <img src={layers} alt="" className='!mt-5 w-[35%]' />
                <h1 className='text-[var(--warm-gold)] text-6xl font-bold !mt-4'>{boneyardCount}</h1>
                <p className='text-lg text-gray-400/70'>Tiles available</p>
                <div className='w-[80%] gap-3 flex flex-col  justify-around !mt-10'>
                    <Button className='!text-[var(--bg-main)] !text-[var(--bg-main)] !text-lg !font-bold !bg-[var(--warm-gold)] !rounded-xl' variant="contained" size='small'
                    disabled={
                        currentTurn!=='human'||
                        gameOver||
                        boneyardCount===0
                    }
                    onClick={handleDraw}
                    > Draw Tile <Plus /></Button>
                    <Button
                                        disabled={
                        currentTurn!=='human'||
                        gameOver||
                        boneyardCount>0
                    }
                    onClick={handlePass}
                    className='!text-[var(--warm-gold)] border !border-2 !text-lg !font-bold !border-[var(--warm-gold)] !rounded-xl' variant="outlined" size='small'>pass turn <SkipForward size={20} className='!ml-2' /></Button>
                </div>

            </div>
            <div className='!p-4 flex-1  !border-2 !border-[var(--warm-gold)] rounded-xl bg-[var(--table-dark)] flex flex-col  '  >
                <h1 className='text-center !mx-auto w-[95%] border-b  !border-[var(--warm-gold)] items-center text-2xl font-semibold !py-2'>Game Activity <RotateCcwClock className='!text-[var(--warm-gold)] !inline !ml-3' size={30} /></h1>
                <p className='text-white text-xl items-center !py-3 !pl-2'>Game Started <CheckCircle className='inline !ml-2 !text-[var(--text-cr)]' /></p>
                <p className='text-white text-xl items-center !py-3 !pl-2'>Tiles distributed <Layers className='inline !ml-2 !text-[var(--text-cr)]' /></p>
                <p className='text-white text-xl items-center !py-3 !pl-2 !text-[var(--text-cr)]'>{currentTurn}<User className='inline !ml-2 ' /></p>
            </div>




        </div>
    )
}

export default GameControl