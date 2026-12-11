import * as React from 'react';
import Button from '@mui/material/Button';
import Dialog from '@mui/material/Dialog';
import DialogActions from '@mui/material/DialogActions';
import DialogContent from '@mui/material/DialogContent';
import DialogContentText from '@mui/material/DialogContentText';
import Slide from '@mui/material/Slide';
import type { TransitionProps } from '@mui/material/transitions';
import { Bot, Handshake, RotateCcw, Trophy } from 'lucide-react';
import s5 from '../assets/Sounds/s5.mp3';
import { useGameStore } from '../Store/gameStore';
import { startGame } from '../services/gameApi';
import { playLoseSound } from '../Utils/sound';

const Transition = React.forwardRef(function Transition(
    props: TransitionProps & {
        children: React.ReactElement<any, any>;
    },
    ref: React.Ref<unknown>,
) {
    return <Slide direction="up" ref={ref} {...props} />;
});

const WinnerModel = () => {
    const winner = useGameStore((state) => state.winner);
    const gameOver = useGameStore((state) => state.gameOver);
    const setGameState = useGameStore((state) => state.setGameState);

    const [loading, setLoadig] = React.useState(false);

    const handleRestart = async () => {
        if (loading) return;
        setLoadig(true);

        try {
            const data = await startGame();
            setGameState(data);
        } catch (error) {
            console.log(error);
        } finally {
            setLoadig(false);
        }
    };

    const winnerCheck = {
        human: {
            title: 'VICTORY',
            description: 'Congratulations! You won the game.',
            icon: Trophy,
        },
        computer: {
            title: 'DEFEAT',
            description: 'Computer won this match. Try again!',
            icon: Bot,
        },
        draw: {
            title: 'DRAW',
            description: 'The match ended in a draw.',
            icon: Handshake,
        },
    };

    const config = winnerCheck[winner ?? 'draw'];
    const Icon = config.icon;

    React.useEffect(() => {
        if (gameOver && winner === 'computer') {
            playLoseSound();
        } else if (gameOver && winner === 'human') {
            const audio = new Audio(s5);
            audio.volume = 0.7;
            audio.play().catch(console.error);
        }
    }, [gameOver, winner]);

    return (
        <>
            <React.Fragment>
                <Dialog
                    open={winner !== null}
                    slots={{
                        transition: Transition,
                    }}
                    keepMounted
                    aria-describedby="alert-dialog-slide-description"
                    role="alertdialog"
                >
                    <div className="!border-2 !border-[var(--warm-gold)] !p-3 bg-[var(--bg-main)]">
                        <DialogContent className="text-center !min-w-[200px] rounded-xl">
                            <DialogContentText id="alert-dialog-slide-description">
                                <div className="!text-center !p-4 bg-[#272F2C] w-fit !mx-auto rounded-full">
                                    <Icon className="!mx-auto !text-[var(--warm-gold)]" size={40} />
                                </div>
                                <p className="!text-[var(--warm-gold)] text-2xl !mt-3 font-semibold">
                                    {config.title}
                                </p>
                                <p className="text-gray-400/70 w-[100%] border-b !my-2 !pb-2 !border-[var(--warm-gold)] items-center">
                                    {config.description}
                                </p>
                                <div className="flex justify-between !mt-3">
                                    <p className="!text-[var(--warm-gold)]">Finished</p>
                                    <p className="text-gray-400/70">status</p>
                                </div>
                            </DialogContentText>
                        </DialogContent>
                        <DialogActions className="!bg-[var(--bg-main)] !text-center">
                            <Button
                                onClick={handleRestart}
                                disabled={loading}
                                className="!font-bold !bg-[var(--warm-gold)] !w-full !text-[var(--bg-main)]"
                            >
                                {loading ? 'Loading...' : 'PLAY AGAIN'}
                                <RotateCcw size={15} className="!ml-2" />
                            </Button>
                        </DialogActions>
                    </div>
                </Dialog>
            </React.Fragment>
        </>
    );
};

export default WinnerModel;
