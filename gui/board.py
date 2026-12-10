from gui.domino_tile import draw_tile

def draw_board(screen  ,y,board):
    print("NEW BOARD IS WORKING")

    count = len(board)
    
    if count == 0 :
        return
    
    availbale_width= screen.get_width()-190
    
    gap =5

    width = min(
        35,
        (availbale_width-count*8-(count-1)*gap)
        // (count*2)
    )
    
    print("Count:", count, "Width:", width)
    
    
    tile_width = width*2+8
    
    
    total_width= count *tile_width+max(0,count-1 )*gap
    
    x=(screen.get_width()-total_width)//2
    
    for i ,tile in enumerate(board):
    
        left,right=tile.get_values()
    
        draw_tile(
            screen,
            x+i*(width*2+8+gap),
            y,
            left,
            right,
            width=width,
            orientation='horizontal'
        )