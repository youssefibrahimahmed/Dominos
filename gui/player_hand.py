from gui.domino_tile import draw_tile
import pygame
def draw_player_hand(screen,y,hand):

    count = len(hand)
    

    if count==0:
        return []
    
    gap=5
    
    availbale_width = screen.get_width()-700
    
    

    width=min(
        50,
        (availbale_width-(count-1)*gap)
    )
    
    total_width = count* width + (count - 1) * gap
    
    x = (screen.get_width() - total_width) // 2
            
    tile_rects =[]
    
    for i ,tile in enumerate(hand):
    
        left,right=tile.get_values()
    
        tile_x= x+i*(width+gap)
    
        draw_tile(
         screen,
         tile_x,
         y,
         left,
         right,
         width=width
        )
        
        rect= pygame.Rect(
             tile_x,
             y,
             width,
             width*2
         )
        
        tile_rects.append(rect)
    
    return tile_rects
        