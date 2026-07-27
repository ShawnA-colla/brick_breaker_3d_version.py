from ursina import *

app = Ursina()


game_over=False
paddle_speed = 10
dx = 0.5
dy = 0.5

# Texts
# Score
score=0
score_text=Text(
    text=f"Score:{score}",
    color=color.white,
    position=(-0.85,0.49,0),
    scale=(2,2,1)
)
# Lives
lives=3
lives_text=Text(
    text=f"Lives:{lives}",
    color=color.white,
    position=(0.7,0.49,0),
    scale=(2,2,1)
)
# Winning message
message=Text(
    text="",
    color=color.green,
    scale=(3,3,1),
    position=(-0.4,0,0)
)
# Entities
# Ball Creation
ball = Entity(
    model="sphere",
    position=(0,-2,0),
    scale=0.5,
    color=color.blue,
    collider="box"
)

# Paddle Creation
paddle = Entity(
    model="cube",
    x=0,
    y=-3,
    z=0,
    scale=(2, 0.5, 1),
    collider="box"
)

# Brick Creation
bricks=[]

# Brick Colors
colors=[
    color.red,
    color.orange,
    color.yellow,
    color.green,
    color.blue,
    color.azure,
    color.violet
]

# Creating Bricks
for row in range(5):
    for col in range(8):
        brick=Entity(
            model="cube",
            scale=(1.5,0.5,1),
            color=colors[row],
            position=(col*1.8-6.3,3.3-row*0.7,0),
            collider="box"
            )
        bricks.append(brick)

def reset_ball1():
    global dx, dy
    ball.position = (0, -2, 0)
    dx *=-1
    dy *=-1
def restart():

    global score,lives,game_over

    score = 0
    lives = 3
    game_over = False

    score_text.text="Score : 0"
    lives_text.text="Lives : 3"
    message.text=""

    reset_ball1()

    for b in bricks:
        destroy(b)

    bricks.clear()

    for row in range(5):

        for col in range(8):

            brick = Entity(
                model='cube',
                scale=(1.5,0.5,1),
                color=colors[row],
                position=(col*1.8-6.3,3.3-row*0.7,0),
                collider='box'
            )

            bricks.append(brick)
def update():
    global dx, dy, score, lives, game_over
    if game_over:
        return

    ball.x += dx * 0.2
    ball.y += dy * 0.2

    if held_keys["left arrow"]:
        paddle.x -= paddle_speed * time.dt

    if held_keys["right arrow"]:
        paddle.x += paddle_speed * time.dt

    paddle.x = clamp(paddle.x, -6, 6)

    if ball.x >= 6:
        dx *= -1

    if ball.x <= -6:
        dx *= -1

    if ball.y >= 3.5:
        dy *= -1

    if ball.y <= -3.5:
        reset_ball1()
        lives -= 1
        lives_text.text = f"Lives:{lives}"

    if ball.intersects(paddle).hit:
        dy *= -1

    for brick in bricks[:]:
        if ball.intersects(brick).hit:
            destroy(brick)
            bricks.remove(brick)
            dy *= -1
            score += 1
            score_text.text = f"Score:{score}"
            break

    if score >= 40:
        message.text = "YOU WON THE GAME!\nPRESS R TO RESTART"
        game_over = True
        message.color=color.green 
    if lives <= 0:
        game_over = True
        message.text = "GAME OVER!\nPRESS R TO RESTART"
        message.color = color.red
def input(key):
    if key == "r":
        restart()


EditorCamera()
app.run()
