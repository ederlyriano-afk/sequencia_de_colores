import random

if __name__ == "__main__":
    red = "\033[31m"
    blue = "\033[32m"
    green = "\033[34m"
    magenta = "\033[35m"
    yellow = "\033[93m"
    reset = "\033[0m"

h_puntos = r"""
┏┓        
┃┃┓┏┏┓╋┏┓┏
┣┛┗┻┛┗┗┗┛┛
          
"""

h_jugar = r"""
┏┳        
 ┃┓┏┏┓┏┓┏┓
┗┛┗┻┗┫┗┻┛ 
     ┛    
"""

h_reglas = r"""
┳┓    ┓   
┣┫┏┓┏┓┃┏┓┏
┛┗┗ ┗┫┗┗┻┛
     ┛    
"""

h_salir = r"""
┳┓    ┓       ╻
┣┫┓┏┏┓┣┓┓┏┏┓  ┃
┻┛┗┫┗ ┗┛┗┫┗   •
   ┛     ┛     
"""

# === variables globales ===
ronda = 1
puntuaciones = {}

# === funciones ===
# 1. Menu
def menu():

    while True:
        opciones = input('Navega escribiendo: "Reglas" | "Puntos" | "Jugar" | "Salir"\n>> ')
        opciones = opciones.lower()

        if opciones == "salir":
            print(h_salir)
            break   
        elif opciones == "reglas":
            print(h_reglas)
            reglas() 
        elif opciones == "puntos":
            print(h_puntos)
            if not puntuaciones:
                print(f'{yellow}🛈 Juega una partida para ganar puntos.{reset}\n - Normal: 100-150 puntos\n - Casual: 0 puntos\n - Retador: 200 puntos\n')
            else:
                tabla_puntos()
        elif opciones == "jugar":
            print(h_jugar)
            jugar()            
        else:
            print(f'\n{yellow}⦸ "{opciones}" No es una opción. Inténtalo de nuevo.{reset}\n')

# 2. Reglas
def reglas():
    print(f'1. El programa organiza aleatoriamente los siguientes colores: \n - {blue}Azul(A){reset}\n - {magenta}Magenta(M){reset}\n - {red}Rojo(R){reset}\n - {green}Verde(V){reset}\n\n2. Tienes que adivinar el orden correcto escribiendo sus iniciales (Ejemplo: "AMRV"). \n\n3. Luego de enviar tu respuesta, el programa te dirá cuántas están en su posición correcta (pero no te dirá cuáles). \n\n4. Debes acertar en todas para ganar.\n\n5. Puedes elegir diferentes dificultades:\n - Normal: 8 intentos (100 o 150 puntos)\n - Casual: intentos ilimitados (pero no ganas puntos)\n - Retador: Solo 3 intentos (200 puntos)\n')

# 3. Aciertos
def contar_aciertos(lista, secreto): # compara posición por possición
    correctos = 0

    for idx in range(len(lista)):
        if lista[idx] == secreto[idx]:
            correctos += 1
           
    return correctos

# 4. Pedir intento
def pedir_intento(intentos): # pide intentos para imprimir el intento en el que se encuentra el usuario
    while True:
        try:
            intento = input(f"Intento {intentos}: ") 
            intento = intento.upper()

            if intento == "SALIR":
                return intento

            if len(set(intento)) != 4: # tamaño de secreto
                raise ValueError
            
            for color in intento:
                if color != "A" and color != "R" and color != "M" and color != "V":
                    raise ValueError

            return intento

        except ValueError:
            print(f"\n{yellow}⦸ Debes escribir la inicial de los colores{reset} {blue}Azul(A){reset}, {red}Rojo(R){reset}, {magenta}Magenta(M){reset} y {green}Verde(V){reset}\n")

# 5. Puntuaciones
def tabla_puntos():
    for ronda, puntos in puntuaciones.items():
        print(f"{ronda}: {puntos}")
    print("\n")

# 6. Jugar
def jugar():
    title_box = f"""╭──────────────────────────────────────────.★..─╮
       ¡Adivina la secuencia de colores!

    {blue}Azul(A){reset} | {red}Rojo(R){reset} | {magenta}Magenta(M){reset} | {green}Verde(V){reset}
╰─..★.──────────────────────────────────────────╯"""

    print(title_box)

    # Variables
    global ronda # ronda aquí es global porque es modificada en la línea 215 y utilizada en la función tabla_puntos()
    secreto = ["A", "R", "M", "V"]
    random.shuffle(secreto)
    print(secreto)
    lista = [] # donde el intento del usuario se convierte en lista 
    aciertos = 0
    puntos = None
    intentos = 1

    # === Selección de dificultad ===
    # lo único que cambia es la línea de while, el bucle es lo mismo
    try:
        dificultad = input("\nEscribe el número del nivel de dificultad [ Normal(1) | Casual(2) | Retador(3) ]\n>> ")

        # Dificultad Normal (1)
        if dificultad == "1":
            while intentos < 9 and contar_aciertos(lista, secreto) != len(secreto):
                intento = pedir_intento(intentos)

                if intento == "SALIR":
                    print("\n")
                    return

                if len(intento) != 4:
                    print(f"\n{yellow}⦸ Te equivocaste e ingresaste más de 4 colores. Intenta de nuevo.{reset}\n")
                    return

                if intentos == 1:
                    for color in intento:
                        lista.append(color)
                else:
                    lista.clear() # para reemplazar y evitar que siga creciendo la lista
                    for color in intento:
                        lista.append(color)
            
                aciertos = contar_aciertos(lista, secreto)
                print(f'{aciertos} son correctos.\n')
                intentos += 1

        # Dificultad Casual (2)
        elif dificultad == "2":
            while contar_aciertos(lista, secreto) != len(secreto): 
                intento = pedir_intento(intentos)

                if intento == "SALIR":
                    print("\n")                    
                    return

                if len(intento) != 4:
                    print(f"\n{yellow}⦸ Te equivocaste e ingresaste más de 4 colores. Intenta de nuevo.{reset}\n")
                    return

                if intentos == 1:
                    for color in intento:
                        lista.append(color)
                else:
                    lista.clear()
                    for color in intento:
                        lista.append(color)
                
                aciertos = contar_aciertos(lista, secreto)
                print(f'{aciertos} son correctos.\n')
                intentos += 1

        # Dificultad Retador (3)
        elif dificultad == "3":
            while intentos < 4 and contar_aciertos(lista, secreto) != len(secreto):
                intento = pedir_intento(intentos)

                if intento == "SALIR":
                    print("\n")                    
                    return

                if len(intento) != 4:
                    print(f"\n{yellow}⦸ Te equivocaste e ingresaste más de 4 colores. Intenta de nuevo.{reset}\n")
                    return

                if intentos == 1:
                    for color in intento:
                        lista.append(color)
                else:
                    lista.clear()
                    for color in intento:
                        lista.append(color)
                
                aciertos = contar_aciertos(lista, secreto)
                print(f'{aciertos} son correctos.\n')
                intentos += 1

        else:
            raise ValueError

    except ValueError:
        print(f'\n{yellow}⦸ No escribiste una entrada válida. Debes ingresar "1", "2", o "3"{reset}\n')
        return

# === Partida ganada: asignación de puntos y guardar en puntuaciones ===
    if aciertos == len(secreto): # verifica victoria con la cantidad de aciertos
        print(f"¡Ganaste en {intentos - 1} intentos!\n")
        
        if dificultad == "3":
            puntos = 200
        elif dificultad == "1" and intentos - 1 <= 4: # el usuario gana 150 si adivina en 4 o menos intentos en modo normal
            puntos = 150
        elif dificultad == "1" and intentos - 1 > 4: 
            puntos = 100
        elif dificultad == "2": # el usuario no gana ningún punto en el modo casual
            puntos = None

        if puntos != None: # solo se guarda en el diccionario de puntuaciones si hay puntos
            puntuaciones[f"Ronda {ronda}"] = puntos
            ronda += 1
    else:
        print(f"Se te acabaron los intentos :( La respuesta era {secreto}\n")

# === bienvenida ===
print("\n\nBienvenido al juego de adivinar la...\n")

bienvenida = r"""
▄▀▀▀  ▄▄   ▄▄▄ ▄  ▄  ▄▄  ▄▄▄   ▄▄▄ ▀  ▄▄▄       ▄▄█  ▄▄       ▄▄▄  ▄▄  █  ▄▄  ▄ ▄▄  ▄▄   ▄▄▄ 
 ▀▀▄ █▀▀▀ █    █  █ █▀▀▀ █  █ █    █ █  █      █  █ █▀▀▀     █    █  █ █ █  █ █▀   █▀▀▀ ▀▀▄▄ 
▀▀▀   ▀▀▀  ▀▀▀  ▀▀▀  ▀▀▀ ▀  ▀  ▀▀▀ ▀  ▀▀▀▀      ▀▀▀  ▀▀▀      ▀▀▀  ▀▀  ▀  ▀▀  ▀     ▀▀▀ ▀▀▀  
"""
print(bienvenida.strip("\n"))
print("\n")

# === llamada del menu ===
menu()