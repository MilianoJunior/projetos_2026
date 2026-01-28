import pyautogui
import time

for i in range(3, 0, -1):
    print(f"Abrindo o navegador em {i} segundos...")
    time.sleep(1)
# Pequena pausa para garantir que o sistema esteja pronto
time.sleep(1)

# Pressiona a tecla Windows para abrir o menu Iniciar
pyautogui.press('win')
time.sleep(1)

# Digita o nome do navegador (ex: 'chrome', 'edge', 'firefox')
pyautogui.write('chrome')
time.sleep(1)

# Pressiona Enter para abrir
pyautogui.press('enter')

# Espera o navegador abrir completamente
time.sleep(3)

# Garante que a barra de endereço esteja selecionada (atalho comum em navegadores)
pyautogui.hotkey('alt', 'd') 
time.sleep(0.5)

# Digita o site
pyautogui.write('www.google.com')
pyautogui.press('enter')

# Espera o Google carregar
time.sleep(2)

# Digita a pesquisa e busca
pyautogui.write('policia penal sc')
pyautogui.press('enter')
