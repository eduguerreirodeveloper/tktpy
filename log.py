import tkinter as tk

janela = tk.Tk()
janela.title('Site Login')
janela.geometry('300x200')

texto = tk.Label(janela, text='Olá, sou o Tkinter !')
texto.pack()

entrada = tk.Entry(janela)
entrada.pack()

## function

def clicar():
    print('Botão clicado')
    nome = entrada.get()
    print(nome)

botao = tk.Button(janela, text='Clique aqui', command=clicar)
botao.pack() 

janela.mainloop()