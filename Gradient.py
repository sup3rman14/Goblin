
import pgzrun, random
WIDTH,HEIGHT=400,400
TITLE="GRADIENT"

def draw():
    radius=250
    r=255
    b=0
    g=random.randint(0,255)
    for i in range(25):
        screen.draw.circle((200,200),radius,(r,b,g))
        radius-=10
        r=r-10
        b=b+10
pgzrun.go()