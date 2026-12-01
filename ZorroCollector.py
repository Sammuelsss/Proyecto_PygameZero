import pgzrun
from random import randint

WIDTH = 800
HEIGHT = 600
NUM_COINS = 50
NUM_RED_COINS = 15
score = 0
game_over = False

fox = Actor("roblox_player")
fox.pos = 100, 100
coins = [Actor("coin") for _ in range(NUM_COINS)] ## For in para manejar la cantidad de monedas que se van a generar
red_coins = [Actor("coin") for _ in range(NUM_RED_COINS)]


def draw():
    screen.fill("blue")
    fox.draw()
    for coin in coins:
        coin.draw()
    for coin in red_coins:
        screen.draw.filled_circle(coin.pos, coin.width // 2, "orange")
    screen.draw.text("Score: " + str(score), color="black", topleft=(10, 10))
    if score > 1000:
        screen.draw.text(
            "Eres una persona rica",
            center=(WIDTH // 2, HEIGHT // 2),
            fontsize=50,
        )
    elif score >= 900:
        screen.draw.text(
            "Eres una persona normal",
            center=(WIDTH // 2, HEIGHT // 2),
            fontsize=50,
        )
    if game_over:
        screen.fill("red")
        screen.draw.text("Final Score: " + str(score), topleft=(10, 10), fontsize=60)
        if score > 1000:
            message = "Eres una persona rica"
        elif score >= 900:
            message = "Eres una persona normal"
        else:
            message = "No eres lo suficientemente rico"
        screen.draw.text(message, center=(WIDTH // 2, HEIGHT // 2), fontsize=50)


def place_coin():
    for coin in coins:
        coin.x = randint(20, WIDTH - 20)
        coin.y = randint(20, HEIGHT - 20)


def place_red_coins():
    for coin in red_coins:
        coin.x = randint(20, WIDTH - 20)
        coin.y = randint(20, HEIGHT - 20)


def time_up():
    global game_over
    game_over = True


def update():
    global score, game_over
    if game_over:
        return

    if keyboard.left:
        fox.x = fox.x - 10
    elif keyboard.right:
        fox.x = fox.x + 10
    elif keyboard.up:
        fox.y = fox.y - 10
    elif keyboard.down:
        fox.y = fox.y + 10

    fox.x = max(fox.width // 2, min(WIDTH - fox.width // 2, fox.x))
    fox.y = max(fox.height // 2, min(HEIGHT - fox.height // 2, fox.y))

    for coin in red_coins:
        if fox.colliderect(coin):
            score = score - 100
            coin.x = randint(20, WIDTH - 20)
            coin.y = randint(20, HEIGHT - 20)
            return

    for coin in coins:
        if fox.colliderect(coin):
            score = score + 10
            coin.x = randint(20, WIDTH - 20)
            coin.y = randint(20, HEIGHT - 20)

clock.schedule(time_up, 60.0)
place_coin()
place_red_coins()
sounds.background.play(-1)
pgzrun.go()
