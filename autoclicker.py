import pyautogui
import keyboard
import time
import threading

Tecla_liga_desliga = "c"
Intervalo_de_clique = 0.001


clicando = False 

print("pressione c para ligar o autoclciker bb")
print("ta desligado bb")
print("-" * 50)

def lopp_cliques():
    global clicando
    while True:
        
        if clicando:
            pyautogui.click()
            time.sleep(Intervalo_de_clique)
        else:
            time.sleep(0.05)

def alternar_clique():
    global clicando 
   
    clicando = not clicando
    if clicando:
        print("ta ligado bb")
    else:
        print("ta desligado bb")

# Configura o botão e inicia o processo
keyboard.add_hotkey(Tecla_liga_desliga, alternar_clique)
threading.Thread(target=lopp_cliques, daemon=True).start()

keyboard.wait()