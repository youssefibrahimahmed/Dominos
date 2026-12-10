import {  User } from 'lucide-react';
import DominoTiles from './DominoTiles';
import { useState } from 'react';
import { useGameStore } from '../Store/gameStore';

const PlayerHand = () => {
    const selected = useGameStore(
        (state)=>state.selectedTileId
    );
    const setSelected = useGameStore(
        (state)=>state.setSelectedTile
    );

    const playerHand = useGameStore(
        (state) => state.playerHand
    )


    return (
        <div className='bg-[var(--table-dark)] !py-5 w-[98%] !my-5 rounded-2xl  !mx-auto border border-[var(--dark-gold)]'>
            <div className='flex gap-5 justify-center flex-wrap !mt-3'>
                {playerHand.map((tile) => (
                    <DominoTiles
                        key={tile.id}
                        left={tile.left}
                        right={tile.right}
                        faceDown={false}
                        selected={selected === (tile.id)}
                        onClick={() => setSelected(selected === (tile.id) ? null : (tile.id))}
                    />
                ))}
            </div>
            <div className='flex items-center gap-3 justify-center !py-5 text-center '>
                <div>
                    <h1 className='font-semibold text-xl'>You</h1>
                    <p className='text-sm text-gray-400/70 !mt-2'>{playerHand.length} . tiles remaining </p>
                </div>
                <div className='bg-[var(--bg-main)] !p-3 text-[var(--dark-gold)]  border border-[var(--dark-gold)] rounded-full'>
                    <User size={30} />
                </div>
            </div>

        </div>
    )
}

export default PlayerHand