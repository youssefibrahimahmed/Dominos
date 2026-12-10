import logo from '../assets/Logo3.png'
import Divider from '@mui/material/Divider';
import { styled } from '@mui/material/styles';
import Box from '@mui/material/Box';
import Paper from '@mui/material/Paper';
import Grid from '@mui/material/Grid';
import type { Orientation, Pip } from '../Types/game'

const Item = styled(Paper)(({ theme }) => ({
    backgroundColor: '#fff',
    ...theme.typography.body2,
    padding: theme.spacing(2),
    textAlign: 'center',
    color: (theme.vars ?? theme).palette.text.secondary,
    ...theme.applyStyles('dark', {
        backgroundColor: '#1A2027',
    }),
}));

type DominoTileProps = {
    left: Pip;
    right: Pip;
    orientation?: Orientation;
    faceDown?: boolean;
    selected?: boolean;
    onClick?: () => void;
}

const pipPattern: Record<Pip, number[]> = {
    0: [],
    1: [4],
    2: [0, 8],
    3: [0, 4, 8],
    4: [0, 2, 6, 8],
    5: [0, 2, 4, 6, 8],
    6: [0, 2, 3, 5, 6, 8],
}


function DominoHalf({ value }: {
    value: Pip;
}) {

    return (
        <Box
            className={` 
                
                w-[80px]  h-[80px]  !px-2  !text-center flex  !items-center`}
        >
            <Grid container spacing={1} columns={3}>
                {Array.from({ length: 9 }).map((_, index) => (
                    <Grid key={index} size={1}
                        className='h-[15px] !flex items-center justify-center text-2xl !font-bold text-black'
                    >
                        {pipPattern[value].includes(index) ? '●' : ''}
                    </Grid>
                ))}
            </Grid>
        </Box>
    )
}


const DominoTiles = ({
    left,
    right,
    orientation = "vertical",//horizontal | vertical
    faceDown = false,
    selected = false,
    onClick }: DominoTileProps) => {
    return (
        <>
            {faceDown ?
                (
                    <div className={`relative z-10 isolate  rounded-sm w-fit`}>

                        <div
                            className={`relative  rounded-sm
                                border-1 border-[var(--dark-gold)]
                                      text-center justify-center flex  items-center  bg-[var(--bg-main)]
                                      ${orientation === 'horizontal' ? 'w-[160px] h-[80px]' : 'h-[160px] w-[80px]'}
                                  
                                  `}
                        >
                            <img src={logo} alt="" className='object-cover w-[65px] ' />
                        </div>
                        <div className={`
                            
                            rounded-sm -z-1  w-full  h-full absolute bg-[var(--tile-shadow)] top-2 `}></div>

                    </div>
                )
                :
                (
                    <div className={` shrink-0 flex items-center justify-center
                        transition-all duration-300 cursor-pointer
                        hover:-translate-y-2 

                            ${selected ? '-translate-y-2 ' : 'translate-y-0'}
                                      ${orientation === 'horizontal' ? 'w-[174px] h-[80px]' : 'h-[174px] w-[80px]'}
                    `}
                        onClick={onClick}
                    >

                        <div className={`
                            ${orientation === 'horizontal' ? '-rotate-90' : 'rotate-0'}
                                relative z-10 isolate w-fit `}

                        >
                            <div className={`bg-[var(--tile-light)] rounded-sm
                            ${selected ? 'ring-4 ring-[#D4AF37]' : ''}`

                            } >
                                <DominoHalf value={left} />
                                <Divider sx={{
                                    width: "85%",
                                    mx: "auto",
                                    marginY: "2px",
                                    borderBottomWidth: "2px",
                                    borderColor: 'var(--tile-shadow)',
                                    borderRadius: "10px",
                                }} />
                                <DominoHalf value={right} />
                            </div>
                            <div className={`
                                      ${orientation === 'horizontal' ?
                                    'rounded-sm -z-1 w-full h-full absolute bg-[var(--tile-shadow)] right-2'
                                    :
                                    'rounded-sm -z-1 w-full h-full absolute bg-[var(--tile-shadow)] top-2'
                                }
                                
                                rounded-sm -z-1 w-full  absolute bg-[var(--tile-shadow) top-0 `}></div>
                        </div>
                    </div>
                )
            }

        </>
    )
}

export default DominoTiles

