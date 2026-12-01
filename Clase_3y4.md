Palabras clave: capítulo 4, clase 2, Coin Collector, zorro, monedas, update, teclado, colliderect, clock.schedule, temporizador, variable booleana, pass
# CAPÍTULO 4 - CLASE 2 DEL CURSO: Coin Collector (El zorro recolector de monedas)
(En este curso la Clase 1 corresponde al Capítulo 3 y la Clase 9 al Capítulo 11. Pedir la "Clase 2" o el "Capítulo 4" es lo mismo.)
- **Qué se ve al terminar:** un zorro y una moneda sobre fondo verde, con el puntaje arriba a la izquierda. El zorro se mueve con las flechas del teclado; al tocar la moneda se suman 10 puntos y la moneda aparece en otro lugar. A los 7 segundos el juego termina: la pantalla se pone rosa y muestra el puntaje final.
- **Concepto nuevo (1-2):** (1) `update()` con el teclado (`keyboard.left`, etc.) y colisión entre Actores con `colliderect`; (2) temporizador con `clock.schedule` y variable booleana `game_over`. Además aparece `pass` como marcador de funciones.
- **Viene de:** Capítulo 3 (Actor, `draw()`, `randint`). El libro dice que este juego funciona de forma parecida y se reutiliza código.
- **Fuente de los PNG:** páginas 60-67 del libro ("Coin Collector"), 8 imágenes incrustadas en la guía en Word del docente.
- **Assets que se usan:** `fox.png` (zorro, 62x83), `coin.png` (moneda, 25x29). Para el reto de cambiar de personaje: `hedgehog.png` (erizo, 55x37), que está en las carpetas Game Files y Hacks and Tweaks.
## Descripción de las imágenes, en orden
1. **Introducción (página 60).** Un zorro astuto recoge monedas antes de que se acabe el tiempo: 10 puntos por moneda y 7 segundos de juego. Captura con el zorro, la moneda y "Score: 0" sobre fondo verde.
2. **Cómo funciona y paso 1 (página 61).** Diagrama de flujo: puntaje en cero; ¿se acabó el tiempo? (sí: mostrar puntaje final); ¿tecla de flecha? (mover zorro); ¿zorro toca la moneda? (sumar puntos y mover la moneda). Paso 1: crear la carpeta `coin-collector` y guardar `coin.py`.
3. **Pasos 2 a 5 (página 62).** Crear la carpeta `images` junto al archivo, copiar `coin.png` y `fox.png`, escribir `WIDTH = 400`, `HEIGHT = 400` y `score = 0`. Recuadro "Patterns" (reutilizar patrones entre juegos).
4. **Pasos 6 a 10 (página 63).** `game_over = False`; crear los Actores `fox` en (100, 100) y `coin` en (200, 200); `draw()` con `screen.fill("green")`, dibujar ambos y el texto "Score"; probar con el comando. Resultado: se ve el zorro, la moneda y el puntaje, pero aún no se puede jugar.
5. **Pasos 11 a 14 (página 64).** Marcadores con `pass` para `place_coin()`, `time_up()` y `update()`; importar `randint`; `place_coin()` con `randint(20, WIDTH - 20)` para x y para y; llamar a `place_coin()` al final. Recuadro "Pass".
6. **Pasos 15 a 18 (página 65).** `time_up()` pone `game_over = True`; `clock.schedule(time_up, 7.0)`; en `draw()`, si `game_over`, pantalla rosa con "Final Score" (`fontsize=60`); `update()` con `keyboard.left` mueve el zorro `fox.x - 2`.
7. **Pasos 19 a 21 (página 66).** `elif` para derecha, arriba y abajo; en `update()`, `global score`, `coin_collected = fox.colliderect(coin)` y, si es verdadero, `score = score + 10` y `place_coin()`. Juego completo.
8. **Hacks and tweaks (página 67).** Cambiar de personaje (`hedgehog = Actor("hedgehog")`), más tiempo (`clock.schedule(time_up, 15.0)`), cambiar el tamaño de `WIDTH` y `HEIGHT`, y mover el zorro más rápido (4 píxeles en lugar de 2).
## Etapas sugeridas para la clase
1. Carpeta, archivo, imágenes `fox.png` y `coin.png`; `WIDTH`, `HEIGHT` y `score`.
2. Crear los Actores y dibujarlos con `draw()` (zorro, moneda y puntaje en pantalla).
3. Poner marcadores `pass` y programar `place_coin()` con `randint`.
4. Programar el temporizador: `time_up()` y `clock.schedule(time_up, 7.0)`; pantalla final rosa.
5. Mover el zorro con las flechas en `update()` y sumar puntos con `colliderect`.
## Código final de referencia (para VS Code)
Solo como meta final: en clase se construye por etapas, nunca se entrega entero de golpe.
```python
import pgzrun
from random import randint
WIDTH = 400
HEIGHT = 400
score = 0
game_over = False
fox = Actor("fox")
fox.pos = 100, 100
coin = Actor("coin")
coin.pos = 200, 200
def draw():
    screen.fill("green")
    fox.draw()
    coin.draw()
    screen.draw.text("Score: " + str(score), color="black", topleft=(10, 10))
    if game_over:
        screen.fill("pink")
        screen.draw.text("Final Score: " + str(score), topleft=(10, 10), fontsize=60)
def place_coin():
    coin.x = randint(20, (WIDTH - 20))
    coin.y = randint(20, (HEIGHT - 20))
def time_up():
    global game_over
    game_over = True
def update():
    global score
    if keyboard.left:
        fox.x = fox.x - 2
    elif keyboard.right:
        fox.x = fox.x + 2
    elif keyboard.up:
        fox.y = fox.y - 2
    elif keyboard.down:
        fox.y = fox.y + 2
    coin_collected = fox.colliderect(coin)
    if coin_collected:
        score = score + 10
        place_coin()
clock.schedule(time_up, 7.0)
place_coin()
pgzrun.go()
```
## Cómo ejecutarlo en VS Code
- Python 3.12 o 3.13 con `pip install pgzero`. Con Python 3.14 o 3.15 pygame no se instala.
- El código lleva `import pgzrun` en la primera línea y `pgzrun.go()` en la última.
- Las imágenes van en una carpeta `images` junto al archivo `.py`, con el nombre exacto que usa el código.
- Ejecutar con el botón Run o con `python archivo.py` desde la carpeta del proyecto.
## Retos de personalización
- **A different Actor:** cambiar el zorro por el erizo (`hedgehog.png`) y actualizar el nombre en todo el programa.
- **Extra time:** `clock.schedule(time_up, 15.0)` para dar más tiempo.
- **Change the playing area:** cambiar `WIDTH` y `HEIGHT` y ver qué otra parte del código hay que ajustar.
- **Go faster:** mover el zorro de 4 en 4 píxeles en lugar de 2.
- **Nota del docente (de tu documento):** para añadir un personaje nuevo, sube su imagen a `images`, crea el Actor correspondiente y cambia el código donde se usaba el anterior.
## Errores típicos de los estudiantes aquí
- Falta `global score` dentro de `update()` (da UnboundLocalError).
- Olvidar llamar a `place_coin()` al final o a `clock.schedule(...)`.
- Escribir `elif` mal o con sangría incorrecta en el bloque del teclado.
- Nombre de imagen que no coincide (`Actor("fox")` busca `images/fox.png`).
- El juego "se acaba solo" a los 7 segundos: es normal, es el temporizador.
- Probar el movimiento y no ver al zorro porque la ventana perdió el foco: hacer clic en la ventana.
