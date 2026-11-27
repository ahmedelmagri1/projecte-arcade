# Projecte Arcade - Mini Arcade en Python

## Descripció

Aquest projecte és una petita màquina àrcade feta en Python que funciona per terminal. En iniciar-la es mostra un menú principal des del qual es pot triar entre dos jocs: Pedra, Paper, Tisora contra un robot i Endevinar el Número.

Al joc de Pedra, Paper, Tisora es pot escollir entre dos modes: "El primer que arribi a 3 victòries" o "Al millor de 5 rondes", i el programa porta el marcador de cada ronda fins a anunciar el guanyador. Al joc d'Endevinar el Número, la màquina pensa un número entre 1 i 100 i va donant pistes ("Massa alt" o "Massa baix") fins que l'endevines, mostrant al final el nombre d'intents.

## Estructura

- `main.py`: menú principal i bucle de l'aplicació.
- `jocs.py`: funcions dels jocs (`janken()` i `nana()`).
- `robot.py`: lògica de l'oponent de la màquina.

## Com executar-lo

1. Tenir instal·lat Python 3.
2. Clonar el repositori:
   ```
   git clone https://github.com/ahmedelmagri1/projecte-arcade.git
   ```
3. Entrar a la carpeta del projecte:
   ```
   cd projecte-arcade
   ```
4. Executar el programa:
   ```
   python main.py
   ```
5. Triar una opció del menú (1, 2 o S per sortir).