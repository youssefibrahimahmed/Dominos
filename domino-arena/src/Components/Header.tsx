import Button from '@mui/material/Button';
import logo from '../assets/Logo3.png'
import { ArrowDownCircle, ChartNoAxesGanttIcon, Rotate3D, RotateCcw } from 'lucide-react';
import { useGameStore } from '../Store/gameStore';
import { useState } from 'react';
import { startGame } from '../services/gameApi';

const Header = () => {

    const setGameState = useGameStore(
        (state) => state.setGameState
    );

    const currentTurn = useGameStore(
        (state) => state.currentTurn
    );

    const [loading, setLoading] = useState(false);
    const handleNewGame = async () => {

        if (loading || currentTurn === "computer") return;

        setLoading(true);

        try {

            const data = await startGame();

            setGameState(data);

        } catch (error) {

            console.error(error);

        } finally {

            setLoading(false);

        }
    };
    return (
        <div className='bg-[var(--bg-main)] text-center items-center !py-2  '    >

            <div className='flex justify-between !mx-auto  items-center w-[90%]'>
                <div className="new-game">
                    <Button variant="contained"
                        onClick={handleNewGame}
                        disabled={loading || currentTurn === "computer"}
                        className='!bg-[var(--warm-gold)] !font-bold !text-[var(--table-frame)]'
                    >New Game <RotateCcw className='!ml-3' size={15} /></Button>
                </div>
                <div className="logo">
                    <img src={logo} alt="" className='w-[100px] ' />
                </div>
                <div className="header text-[var(--text-cr)] font-bold">
                    <h1>Local Match ●</h1>
                </div>
            </div>
            <div className='bg-[var(--dark-gold)] h-[1px] !my-2 !mx-auto w-[90%]'></div>
        </div>
    )
}

export default Header