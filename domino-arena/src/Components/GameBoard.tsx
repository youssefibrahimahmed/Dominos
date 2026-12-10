import React from 'react'
import ComputerHand from './ComputerHand'
import Board from './Board'
import PlayerHand from './PlayerHand'
import GameControl from './GameControl'

const GameBoard = () => {
    const list: React.ComponentProps<typeof Board>['list'] = []
    return (
        <div className='w-[100%] min-w-0 min-h-[650px] !mx-auto !py-5 rounded-2xl border-10 border-[var(--table-frame)] bg-[var(--table-green)]'>
            <ComputerHand />
            <Board
                list={list}
            />
            <PlayerHand />
        </div>
    )
}

export default GameBoard