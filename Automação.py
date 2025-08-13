import pyautogui
import time
import pandas

#pyautogui -> fazer automações com python
pyautogui.PAUSE = 0.5
#apertar win
pyautogui.press("win")

#escrever chorme no win
pyautogui.write("chrome")

#enter para abrir chrome
pyautogui.press("enter")
time.sleep(1.5)
#digitar link
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
time.sleep(1)
#entrar no site
pyautogui.press("enter")

#esperar 3 segundos
time.sleep(1)

#clicar para fazer loguin

#inserir gmail
pyautogui.press("tab")
pyautogui.write("gribeiro030406@gmail.com")
#inserir senha
pyautogui.press("tab")
pyautogui.write("26863470")
#botão logar
pyautogui.press("tab")
pyautogui.press("enter")

time.sleep(1)
#pyautogui.click(x=718, y=258)

# Passo 1: entrar no sistema da empresa: https://dlp.hashtagtreinamentos.com/python/intensivao/login.
# Passo 2: Fazer loguin.
# Passo 3 importar base de dados.

tabela = pandas.read_csv("produtos.csv")  

# Passo 4: Cadastrar produto.

for linha in tabela.index: # para cada linha da minha tabela
    pyautogui.click(x=748, y=262)

    codigo = tabela.loc[linha, "codigo"]
    pyautogui.write(codigo)
    pyautogui.press("tab") #passar para o próximo campo

    marca = tabela.loc[linha, "marca"]
    pyautogui.write(marca)
    pyautogui.press("tab") #passar para o próximo campo

    tipo = tabela.loc[linha, "tipo"]
    pyautogui.write(tipo)
    pyautogui.press("tab") #passar para o próximo campo

    categoria = str(tabela.loc[linha,"categoria" ])
    pyautogui.write(categoria)
    pyautogui.press("tab") #passar para o próximo campo

    preco_unitario = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco_unitario)
    pyautogui.press("tab") #passar para o próximo campo

    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab") #passar para o próximo campo

    obs = str(tabela.loc[linha, "obs"])

    if obs != "nan":
        pyautogui.write(obs)

    pyautogui.press("tab") #passou para o botão enviar
    pyautogui.press("enter")
    pyautogui.scroll    (-10000)
    time.sleep(1.0)
    pyautogui.scroll    (10000)

# Passo 5: Repetir para todos os produtos.
#atalho
#pyautogui.hotkey("")