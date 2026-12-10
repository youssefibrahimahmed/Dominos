import './App.css'
import { useEffect } from 'react';
import Header from './Components/Header';
import GameBoard from './Components/GameBoard';
import GameControl from './Components/GameControl';
import WinnerModel from './Components/WinnerModel';
import { useGameStore } from './Store/gameStore';
import { computerTurn, startGame } from './services/gameApi';
import { playRandomSound } from './Utils/sound';

function App() {


  const currentTurn = useGameStore((state) => state.currentTurn)
  const gameOver = useGameStore((state) => state.gameOver)
  const board = useGameStore((state) => state.board)
  const computerCount = useGameStore((state) => state.computerCount)
  const setGameState = useGameStore((state) => state.setGameState);

  useEffect(() => {

    if (currentTurn !== "computer" || gameOver) {
      return;
    }

    const timer = setTimeout(async () => {

      try {

        const data = await computerTurn();
        if (data.board.length > board.length) {
          playRandomSound();
        }
        setGameState(data);

      } catch (error) {

        console.error(error);

      }

    }, 1000);

    return () => clearTimeout(timer);

  }, [currentTurn, gameOver, board, computerCount, setGameState]);



  useEffect(() => {
    startGame()
      .then((data) => {
        setGameState(data)
        console.log(data)
      })
      .catch((error) => {
        console.log(error)
      })
  }, [setGameState]);

  return (
    <div className='min-h-screen flex flex-col bg-[var(--bg-main)] items-strech'>
      <Header />
      <main
        dir='ltr'
        className='grid grid-cols-[300px_minmax(0,1fr)] gap-4 !p-4'>
        <GameControl />
        <GameBoard />


      </main>
      <WinnerModel />
    </div>
  )
}

export default App
/**    <div className="min-h-screen flex justify-center items-center">
        <div className="flex gap-5">
    <DominoTiles
            left={6}
            right={6}
            onClick={() => setSelected(1)}
            selected={selected === 1}
          />
 <DominoTiles
          left={1}
          right={5}
          onClick={() => setSelected(2)}
          selected={selected===2}
        />
        <DominoTiles
          left={2}
          right={4}
          onClick={() => setSelected(3)}
          selected={selected===3}

        />
        <DominoTiles
        left={3}
        right={3}
        onClick={() => setSelected(4)}
          selected={selected===4}
        />
        </div>
      </div>
   */