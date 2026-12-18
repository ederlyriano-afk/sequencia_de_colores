# La secuencia de colores
Un juego divertido donde pones a prueba tu lógica adivinando la secuencia secreta de colores y sumando puntos según la dificultad.

¡Invita a tus amigos! ¿Quién es el mejor? 〜⁠(⁠꒪⁠꒳⁠꒪⁠)⁠〜

## Requisitos
- Python 3
- Terminal que soporte colores y Unicode

## Cómo ejecutarlo
1. Descarga `colores.py` y abre tu terminal en el directorio.
2. Escribe `py colores.py` o `python colores.py`.

## Cómo jugar
### 1. Navegar
Desde que entras, puedes navegar por el menú escribiendo cualquiera de las siguientes opciones:
- **Reglas:** Te imprime las reglas del juego.
- **Puntos:** Te muestra los puntos que ganaste por ronda.
- **Jugar:** Te pide el nivel de dificultad y entras al modo de juego.
- **Salir:** Sales del programa.

### 2. Jugar
- Escribe el **NÚMERO** del nivel que quieres jugar:
  - `1` = Normal, `2` = Casual, `3` = Retador
- Tienes 4 colores organizados aleatoriamente: **Azul (A)**, **Rojo (R)**, **Magenta (M)** y **Verde (V)**.
- Para adivinar la secuencia de estos colores, debes escribir sus iniciales según el orden que crees:
  - Ejemplos de formas válidas: `ARMV` o `armv`
- El programa contará tu intento y te dirá cuántos tienes en su posición correcta, pero nunca cuáles. Debes utilizar la lógica y comparar tus intentos anteriores para ganar.
- Puedes regresar al menú en cualquier momento durante la partida escribiendo `salir` o `SALIR`.

## Los niveles de dificultad
| Modo | Intentos | Puntos |
| :--- | :---: | :--- |
| **Normal** | 8 | 100 pts (150 pts en ≤ 4 intentos) |
| **Casual** | Ilimitados | Sin puntos |
| **Retador** | 3 | 200 pts |

## Sobre el proyecto
Este es un proyecto final de la clase Fundamentos de Programación con Python (`PYT-101-C-2026-04-AF`) del ITLA.

La razón por la cual escogí este juego como proyecto fue por una idea ambiciosa que tenía en un junte familiar.

La tía Tere vino de visita desde Estados Unidos hasta aquí, República Dominicana. Es la típica tía que trae regalos para todos, pero para ganarlos había que jugar sus juegos. Entre esos juegos estaba este mismo que programé. Es un juego popular, especialmente en redes sociales.

Esa noche me di cuenta de que este juego es de lógica y deducción. En ese tiempo estaba estudiando para una competencia de lógica y razonamiento. Se me había ocurrido: ¿Qué tal si hago un programa que me diga la certeza de la posición de los colores?

Llega un momento que, de tantos intentos, las combinaciones se van volviendo pocas. El problema está en retener la información de los intentos anteriores. Por esto se me ocurrió la gran idea de hacer un programa que te ayude en eso. Se considera trampa porque te facilita y te ayuda a pensar, pero considero que es interesante en términos de código y diseño.

Este programa todavía no tiene esa parte del código. Lo primero es programar el juego tal cual, así que aquí está. Por ahora, será otro proyecto aparte mientras mejoro mis habilidades de Python. Espero que disfruten del programa.

### Limitaciones y posibles mejoras
- El código de los tres niveles en `jugar()` está repetido. Se puede mejorar, pero en el momento no se me ha ocurrido cómo.
- Agregar un indicador que permita ver el modo del juego de cada ronda en la tabla de puntuaciones.
- Los puntos se pierden al cerrar el programa.
- Siempre son los mismos 4 colores sin repetirse. En un futuro me gustaría expandir las opciones y hacer más modos de juego.
- No está optimizado para jugar multijugador, ya que si juegas con un amigo en el mismo terminal puede haber confusión con los puntos.
