import pgzrun ## nos sirve para habilitar la librería pgzero
from random import randint ## nos sirve para generar números aleatorios
WIDTH = 400 ## ancho de la ventana
HEIGHT = 400 ## alto de la ventana
apple = Actor("apple") ## creamos un actor llamado apple y le asignamos la imagen "apple"
ball_x = 0 ## coordenada x de la pelota
ball_y = 0 ## coordenada y de la pelota
BALL_RADIUS = 60## radio de la pelota
score = 0
lives = 3
message = "Haz clic en la manzana"

def place_objects():
    global ball_x, ball_y
    apple.x = randint(50, WIDTH - 50)
    apple.y = randint(80, HEIGHT - 50)
    ball_x = randint(50, WIDTH - 50)
    ball_y = randint(80, HEIGHT - 50)

def draw():
    screen.clear()
    apple.draw()
    screen.draw.filled_circle((ball_x, ball_y), BALL_RADIUS, "red")
    screen.draw.text("Aciertos: " + str(score), (15, 10), fontsize=35, color="white") ## mostramos el puntaje en la esquina superior izquierda
    screen.draw.text("Corazones: " + "♥" * lives, (WIDTH - 220, 10), fontsize=35, color="pink") ## mostramos los corazones en la esquina superior derecha
    screen.draw.text(message, center=(WIDTH / 2, HEIGHT - 30), fontsize=30, color="yellow") ## mostramos el mensaje en la parte inferior de la pantalla

def on_mouse_down(pos): 
    global score, lives, message
    distance_to_ball = ((pos[0] - ball_x) ** 2 + (pos[1] - ball_y) ** 2) ** 0.5
    if apple.collidepoint(pos):
        score += 1
        if lives < 5:
            lives += 1
        message = "¡Buen tiro! Recuperaste un corazón"
        place_objects()
    elif distance_to_ball <= BALL_RADIUS:
        lives = max(1, lives - 1)
        message = "Esa era la pelota. ¡Te queda " + str(lives) + " corazón!"
        place_objects()
    else:
        lives = max(1, lives - 1)
        message = "Sigue intentando. ¡Te queda " + str(lives) + " corazón!"

place_objects()
pgzrun.go()