---
marp: true
---

# Clase 1: ¡Dispara a la manzana! (Shoot the Fruit)
Basada en: cap03-shoot-the-fruit.md

## 1. Hito jugable
Al terminar, verás una manzana en pantalla. Al hacer clic sobre ella, el sistema dirá *"Good shot!"* y la manzana saltará a una posición aleatoria. Si fallas el tiro, mostrará *"You missed!"* y el juego se cerrará.

---

## 2. Objetivo de aprendizaje
Aprender qué es un Actor en Pygame Zero, cómo funcionan las coordenadas $(X, Y)$, y cómo tomar decisiones con if / else ante un clic usando collidepoint y números al azar con randint.

---

## 3. Materiales necesarios
- Computador con Python (3.12 o 3.13) y Pygame Zero (pgzero) instalado.
- Editor de código (VS Code / Thonny).
- Carpeta de assets (images/).
---

## 4. Assets de esta clase
| Archivo | Qué representa | Uso |
| :--- | :--- | :--- |
| apple.png | Manzana | Objetivo que el jugador debe cliquear. Va dentro de la carpeta images/. |
---

## 5. Repaso del Nivel 1 (3-5 min)
Mini-ejercicio: Pedir a los estudiantes que escriban una función rápida en Python que imprima *"¡Juego listo!"* para recordar la sintaxis de def y sangrías.

---

## 6. Explicación del concepto (10-15 min)
- El mapa del juego (Coordenadas): La pantalla es un plano donde $(0,0)$ está arriba a la izquierda. La $X$ mueve la fruta a la derecha y la $Y$ hacia abajo.
- El Actor: Es como un títere digital que combina una imagen y una posición en el mapa (apple.x, apple.y).
- Detección de clics: on_mouse_down(pos) escucha cuando presionamos el mouse, y apple.collidepoint(pos) revisa si el puntero tocó a la fruta.
---

## 7. Construcción por etapas (25-30 min)

### Etapa 1: Crear carpeta, Actor y dibujarlo

import pgzrun  # Importa el motor de juegos

apple = Actor("apple")  # Crea el personaje usando images/apple.png


def draw():
    screen.clear()  # Limpia la pantalla (fondo negro)
    apple.draw()  # Dibuja la manzana en (0,0)


pgzrun.go()  # Arranca el juego

*Se ve:* Una ventana negra con la manzana fija en la esquina superior izquierda.

---

### Etapa 2: Mover la manzana a una posición inicial

import pgzrun

apple = Actor("apple")


def place_apple():
    apple.x = 300  # Posición horizontal
    apple.y = 200  # Posición vertical


def draw():
    screen.clear()
    apple.draw()


place_apple()  # Coloca la manzana al iniciar
pgzrun.go()

*Se ve:* La manzana aparece centrada en las coordenadas $(300, 200)$.

---

### Etapa 3: Detectar clics sobre la manzana

import pgzrun

apple = Actor("apple")


def place_apple():
    apple.x = 300
    apple.y = 200


def draw():
    screen.clear()
    apple.draw()


def on_mouse_down(pos):
    if apple.collidepoint(pos):  # ¿El clic tocó la manzana?
        print("Good shot!")
    else:
        print("You missed!")
        quit()  # Cierra el juego al fallar


place_apple()
pgzrun.go()

*Se ve:* Si cliqueas la manzana, la consola imprime *"Good shot!"*. Si cliqueas fuera, sale *"You missed!"* y el juego termina.

---

### Etapa 4: Posición aleatoria con randint

import pgzrun
from random import randint  # Para generar números al azar

apple = Actor("apple")


def place_apple():
    apple.x = randint(10, 700)  # X aleatorio entre 10 y 700
    apple.y = randint(10, 500)  # Y aleatorio entre 10 y 500


def draw():
    screen.clear()
    apple.draw()


def on_mouse_down(pos):
    if apple.collidepoint(pos):
        print("Good shot!")
        place_apple()  # Mueve la manzana a otro lado
    else:
        print("You missed!")
        quit()


place_apple()
pgzrun.go()

*Se ve:* Cada vez que aciertes, la manzana saltará inmediatamente a un lugar diferente de la pantalla.

---

## 8. Reto de personalización (5-10 min)
- Fruit salad: Cambia Actor("apple") por otra fruta (ej. Actor("kiwi")) guardando su imagen en images/.
- Modo sin fin: Ajusta el juego para que nunca pierdas
- Hacer que los aciertos recuperen corazones
- Jugar con la resolucion
- Personalizar a tu gusto

---

## 9. Cierre y repaso (5 min)
1. ¿En qué parte de la pantalla está el punto $(0,0)$?
2. ¿Qué función de Pygame Zero revisa si hicimos clic sobre un Actor?
3. ¿Qué hace randint(10, 700)?
---

## 10. Tarea
Crear una variable score = 0 que sume $+1$ punto cada vez que aciertes e imprimir el puntaje en consola.



---
*Clase preparada basada en cap03-shoot-the-fruit.md.* 