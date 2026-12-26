import pyxel
pyxel.init(1000,350)
rect_x=10
rect_y=10
rect_w=5
rect_h=5

def update():
    global rect_w,rect_h,rect_x,rect_y
    if pyxel.btn(pyxel.KEY_RIGHT):
        rect_x+=100
    if pyxel.btn(pyxel.KEY_LEFT):
        rect_x-=100
    if pyxel.btn(pyxel.KEY_UP):
        rect_y-=100
    if pyxel.btn(pyxel.KEY_DOWN):
        rect_y+=100

    if pyxel.btn(pyxel.KEY_D):
        rect_w+=10
    if pyxel.btn(pyxel.KEY_A):
        rect_w-=10
    if pyxel.btn(pyxel.KEY_W):
        rect_h-=10
    if pyxel.btn(pyxel.KEY_S):
        rect_h+=10


def draw():
    pyxel.cls(0)
    pyxel.rect(rect_x,rect_y,rect_w,rect_h,7)
pyxel.run(update,draw)