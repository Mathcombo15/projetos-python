import pyautogui
import time
import pandas as pd

# pyautogui.click -> clicar em algum lugar
# pyautogui.press -> apertar 1 tecla
# pyautogui.write -> escrever um texto

pyautogui.PAUSE = 0.5

# Passo 1: Entrar no sistema da empresa - https://dlp.hashtagtreinamentos.com/python/intensivao/login
# Abrir navegador
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

# Digitar o site
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")

# Espera 3 segundos
time.sleep(3)

# Passo 2: Fazer login
# preencer email
pyautogui.click(x=1218, y=506) # Posição do campo login
pyautogui.write("mathcombo15@gmail.com")

# preencher a senha
pyautogui.press("tab")
pyautogui.write("projeto2025")

# botao logar
pyautogui.press("tab")
pyautogui.press("enter")

#espera de 3s
time.sleep(3)

# Passo 3: Importar a base de dados
tabela = pd.read_csv('produtos.csv')
print(tabela)

# Passo 4: Cadastrar 1 produto
for linha in tabela.index: # para cada linha da minha tabela

    pyautogui.click(x=1247, y=380)

    codigo = tabela.loc[linha, "codigo"]
    pyautogui.write(codigo)

    pyautogui.press("tab") # passar para o próximo campo
    marca = tabela.loc[linha, "marca"] 
    pyautogui.write(marca)

    pyautogui.press("tab") # passar para o próximo campo
    tipo = tabela.loc[linha, "tipo"]
    pyautogui.write(tipo)

    pyautogui.press("tab") # passar para o próximo campo
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)

    pyautogui.press("tab") # passar para o próximo campo
    preco_unitario = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco_unitario)

    pyautogui.press("tab") # passar para o próximo campo
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)

    pyautogui.press("tab") # passar para o próximo campo
    obs = str(tabela.loc[linha, "obs"])
    
    if obs != "nan":
        pyautogui.write(obs)

    pyautogui.press("tab") # passa para o botao enviar
    pyautogui.press("enter")

    pyautogui.scroll(10000)
# Passo 5: Repetir para todos os produtos
