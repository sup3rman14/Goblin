import pgzrun,random
WIDTH,HEIGHT=800,800
goblin=Actor("goblin")
goblin.pos=random.randint(75,WIDTH-75),random.randint(75,HEIGHT-75)
def draw():
    screen.clear()
    goblin.draw()




def on_mouse_down(pos):
    if goblin.collidepoint(pos):
        goblin.pos=random.randint(75,WIDTH-75),random.randint(75,HEIGHT-75)




pgzrun.go()