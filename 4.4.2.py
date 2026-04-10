import turtle
class Figure:
    def __init__(self):
        self.x, self.y = 0, 0
        self.t = turtle.Turtle()
        self.t.hideturtle()
        self.t.speed(0)
        self.t.pensize(3)
    def setPosition(self, x, y):
        self.x, self.y = x, y
    def draw(self, color):
        pass
    def show(self):
        self.draw("black")
class Cross(Figure):
    def draw(self, color):
        self.t.pencolor(color)
        s = 15
        coords = [((self.x-s, self.y-s), (self.x+s, self.y+s)),
                  ((self.x-s, self.y+s), (self.x+s, self.y-s))]
        for start, end in coords:
            self.t.penup(); self.t.goto(start); self.t.pendown(); self.t.goto(end)
    def show(self): self.draw("blue")

class Circle(Figure):
    def draw(self, color):
        self.t.pencolor(color)
        self.t.penup(); self.t.goto(self.x, self.y - 18); self.t.pendown(); self.t.circle(18)
    def show(self): self.draw("red")

class Grid(Figure):
    def draw(self, color):
        self.t.pencolor(color)
        for p in [-30, 30]:
            self.t.penup(); self.t.goto(p, -90); self.t.pendown(); self.t.goto(p, 90)
            self.t.penup(); self.t.goto(-90, p); self.t.pendown(); self.t.goto(90, p)
screen = turtle.Screen()
screen.setup(300, 300)
screen.getcanvas().config(highlightthickness=0)

grid = Grid(); grid.show()
board = [None] * 9
centers = [(-60, 60), (0, 60), (60, 60),
           (-60, 0),  (0, 0),  (60, 0),
           (-60, -60),(0, -60),(60, -60)]
turn, game_over = "X", False

def draw_final_line(a, c):
    l = turtle.Turtle(); l.hideturtle(); l.pensize(5); l.pencolor("green")
    dx = (centers[c][0] - centers[a][0]) * 0.2
    dy = (centers[c][1] - centers[a][1]) * 0.2
    l.penup()
    l.goto(centers[a][0] - dx, centers[a][1] - dy)
    l.pendown()
    l.goto(centers[c][0] + dx, centers[c][1] + dy)

def check_winner():
    wins = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]
    for a, b, c in wins:
        if board[a] and board[a] == board[b] == board[c]:
            draw_final_line(a, c)
            return True
    return False

def play(x, y):
    global turn, game_over
    if game_over: return
    col, row = int((x + 90) // 60), int((90 - y) // 60)
    if 0 <= col < 3 and 0 <= row < 3:
        idx = row * 3 + col
        if board[idx] is None:
            f = Cross() if turn == "X" else Circle()
            board[idx] = turn
            f.setPosition(*centers[idx]); f.show()
            if check_winner(): game_over = True
            turn = "O" if turn == "X" else "X"

screen.listen()
screen.onclick(play)
turtle.done()