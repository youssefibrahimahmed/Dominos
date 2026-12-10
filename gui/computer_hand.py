from gui.domino_tile import draw_tile

def draw_computer_hand(screen,x,y,count=7):
    width=40
    gap=10
    total_width = count * width + (count - 1) * gap
    x = (screen.get_width() - total_width) // 2
    for i in range(count):
        draw_tile(
            screen,
            x+i*(width+gap),
            y,
            0,0,
            width=width,
            
            faceDown=True
        )