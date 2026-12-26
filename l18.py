import pyxel
pyxel.init(100,100)
rect_x=10
rect_y=10
rect_w=10
rect_h=10

def update():
    global rect_w,rect_h,rect_x,rect_y
    if pyxel.btn(pyxel.KEY_RIGHT):
        rect_x+=1
    if pyxel.btn(pyxel.KEY_LEFT):
        rect_x-=1
    if pyxel.btn(pyxel.KEY_UP):
        rect_y-=1
    if pyxel.btn(pyxel.KEY_DOWN):
        rect_y+=1

    if pyxel.btn(pyxel.KEY_D):
        rect_w+=1
    if pyxel.btn(pyxel.KEY_A):
        rect_w-=1
    if pyxel.btn(pyxel.KEY_W):
        rect_h-=1
    if pyxel.btn(pyxel.KEY_S):
        rect_h+=1


def draw():
    pyxel.cls(0)
    pyxel.rect(rect_x,rect_y,rect_w,rect_h,10)
pyxel.run(update,draw)