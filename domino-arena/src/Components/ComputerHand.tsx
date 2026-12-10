import { Bot } from 'lucide-react';
import DominoTiles from './DominoTiles';
import type { Pip } from '../Types/game';
import { useGameStore } from '../Store/gameStore';

// interface Tile {
//     left: Pip;
//     right: Pip;
//     seleted?: boolean;
//     orientation?: 'vertical' | 'horizontal';
//     faceDown?: boolean;
// }

const ComputerHand = () => {
    // const tiles: Tile[] = [
    //     {
    //         left: 5,
    //         right: 4,
    //         orientation: 'vertical',
    //         faceDown: true
    //     },
    //     {
    //         left: 5,
    //         right: 4,
    //         orientation: 'vertical',
    //         faceDown: true
    //     },
    //     {
    //         left: 5,
    //         right: 4,
    //         orientation: 'vertical',
    //         faceDown: true
    //     },
    //     {
    //         left: 5,
    //         right: 4,
    //         orientation: 'vertical',
    //         faceDown: true
    //     },
    //     {
    //         left: 5,
    //         right: 4,
    //         orientation: 'vertical',
    //         faceDown: true
    //     },
    //     {
    //         left: 5,
    //         right: 4,
    //         orientation: 'vertical',
    //         faceDown: true
    //     },
    //     {
    //         left: 5,
    //         right: 4,
    //         orientation: 'vertical',
    //         faceDown: true
    //     },
    // ]

    const computerCount = useGameStore(
        (state) => state.computerCount
    )
    return (
        <div className='bg-[var(--table-dark)] !py-5 w-[98%] !my-5 rounded-2xl  !mx-auto border border-[var(--dark-gold)]'>
            <div className='flex items-center gap-3 justify-center !py-5 text-center '>
                <div>
                    <h1 className='font-semibold text-xl'>Computer</h1>
                    <p className='text-sm text-gray-400/70 !mt-2'>{computerCount} . tiles remaining</p>
                </div>
                <div className='bg-[var(--bg-main)] !p-3 text-[var(--dark-gold)]  border border-[var(--dark-gold)] rounded-full'>
                    <Bot size={30} />
                </div>
            </div>
            <div className='flex gap-5 justify-center flex-wrap !mt-3'>
                {Array.from({ length: computerCount }).map((_, index) => (
                    <DominoTiles
                        key={index}
                        left={0}
                        right={0}
                        faceDown={true}

                    />
                ))}
            </div>

        </div>
    )
}

export default ComputerHand