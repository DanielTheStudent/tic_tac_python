from tkinter import *
from tkinter import messagebox
from datetime import datetime
import time
from playsound3 import playsound

def play_sound():
        playsound("hit.mp3", block=False)

start_time = time.perf_counter()

now = datetime.now()

hora = now.strftime("%H:%M:%S")

ovo = " "
homi = " "
nin = " "


file_name = "log.txt"
conteudo = "O jogo comecou as\n" + hora

with open(file_name, 'w') as file:
    file.write("o jogo comecou as:\n" + hora)


jogo = Tk()
jogo.title("Jogo do Eggman")
jogo.iconbitmap("masterplan.ico")

clicked = True
count = 0
pontO = 0
pontH = 0

def acabador():
    global hora, now
    global eggWon
    eggWon = False
    global pontH, pontT, pontO
    global homi, nin
    messagebox.showinfo("Jogo do Eggman", "O ovo e o homem se cansaram de brigar e viraram amigos e tiveram uma familha\n")
    quebrar_botoes()
    now = datetime.now()
    hora = now.strftime("%H:%M:%S")
    nin = "ninguem ganhou"
    conteudo ="\n" + "quem ganhou:\n" + nin + "\n" + "o jogo acabou as:\n" + hora
    with open(file_name, 'a') as file:
        file.write(conteudo) 


def fim_homi():
    global hora, now
    global eggWon
    eggWon = False
    global pontH, pontT, pontO
    global homi, nin
    eggWon = True
    pontH += 1
    pontT = (pontH, pontO)
    messagebox.showinfo("Jogo do EggMan", "O homem frita o ovo!")
    quebrar_botoes() 
    now = datetime.now()
    hora = now.strftime("%H:%M:%S")
    homi = "o homem ganhou" 
    conteudo ="\n" + "quem ganhou:\n" + homi + "\n" + "o jogo acabou as:\n" + hora
    with open(file_name, 'a') as file:
        file.write(conteudo)    

    

def fim_ovo():
    global hora, now
    global eggWon
    eggWon = False
    global pontH, pontT, pontO
    global ovo, nin

    eggWon = True
    pontO += 1
    pontT = (pontH, pontO)
    messagebox.showinfo("Jogo do EggMan", "O ovo foge do homem!")
    quebrar_botoes()
    now = datetime.now()
    hora = now.strftime("%H:%M:%S")
    ovo = "O ovo ganhou"
    conteudo ="\n" + "quem ganhou:\n" + ovo + "\n" + "o jogo acabou as:\n" + hora
    with open(file_name, 'a') as file:
            file.write(conteudo) 

# Implementar PLACAR
# Numero total de jogos
# numero de vitorias para cada jogador
# Exemplo: Total de jogos 12, homem = 6, ovo = 6

def quebrar_botoes():
    bu1.config(state=DISABLED)
    bu2.config(state=DISABLED)
    bu3.config(state=DISABLED)

    bu4.config(state=DISABLED)
    bu5.config(state=DISABLED)
    bu6.config(state=DISABLED)

    bu7.config(state=DISABLED)
    bu8.config(state=DISABLED)
    bu9.config(state=DISABLED)

# otimizar as mensagens do jogo

# melhorar esta função dexiando mais simples e sem tantas repetições
# criar uma função que percorre a grade 9x9 e analisa as posições de cada item
def checkH():
    global hora, now
    global eggWon
    eggWon = False
    global pontH, pontT, pontO
    global homi, nin

    if  bu1["text"] == "👨" and bu2["text"] == "👨" and bu3["text"] == "👨":
        bu1.config(bg = "red")
        bu2.config(bg = "red")
        bu3.config(bg = "red")
        fim_homi()

    elif  bu4["text"] == "👨" and bu5["text"] == "👨" and bu6["text"] == "👨":
        bu4.config(bg = "red")
        bu5.config(bg = "red")
        bu6.config(bg = "red")
        fim_homi()

    elif  bu7["text"] == "👨" and bu8["text"] == "👨" and bu9["text"] == "👨":
        bu7.config(bg = "red")
        bu8.config(bg = "red")
        bu9.config(bg = "red")  
        fim_homi()

    elif  bu2["text"] == "👨" and bu5["text"] == "👨" and bu8["text"] == "👨":
        bu2.config(bg = "red")
        bu5.config(bg = "red")
        bu8.config(bg = "red")
        fim_homi()

    elif  bu3["text"] == "👨" and bu6["text"] == "👨" and bu9["text"] == "👨":
        bu3.config(bg = "red")
        bu6.config(bg = "red")
        bu9.config(bg = "red")
        fim_homi() 

    elif  bu1["text"] == "👨" and bu5["text"] == "👨" and bu9["text"] == "👨":
        bu1.config(bg = "red")
        bu5.config(bg = "red")
        bu9.config(bg = "red")
        fim_homi()

    elif  bu3["text"] == "👨" and bu5["text"] == "👨" and bu7["text"] == "👨":
        bu3.config(bg = "red")
        bu5.config(bg = "red")
        bu7.config(bg = "red")
        fim_homi()


    if count == 9  and eggWon == False:
        acabador()

def checkO():
    global hora, now
    global eggWon
    eggWon = False
    global pontH, pontT, pontO
    global ovo, nin

    if bu1["text"] == "🥚" and bu2["text"] == "🥚" and bu3["text"] == "🥚":
        bu1.config(bg = "green")
        bu2.config(bg = "green")
        bu3.config(bg = "green")
        fim_ovo()

    elif  bu4["text"] == "🥚" and bu5["text"] == "🥚" and bu6["text"] == "🥚":
        bu4.config(bg = "green")
        bu5.config(bg = "green")
        bu6.config(bg = "green")
        fim_ovo()

    elif  bu7["text"] == "🥚" and bu8["text"] == "🥚" and bu9["text"] == "🥚":
        bu7.config(bg = "green")
        bu8.config(bg = "green")
        bu9.config(bg = "green")
        fim_ovo()

    elif  bu2["text"] == "🥚" and bu5["text"] == "🥚" and bu8["text"] == "🥚":
        bu2.config(bg = "green")
        bu5.config(bg = "green")
        bu8.config(bg = "green")
        fim_ovo()

    elif  bu3["text"] == "🥚" and bu6["text"] == "🥚" and bu9["text"] == "🥚":
        bu3.config(bg = "green")
        bu6.config(bg = "green")
        bu9.config(bg = "green")
        fim_ovo()

    elif  bu1["text"] == "🥚" and bu5["text"] == "🥚" and bu9["text"] == "🥚":
        bu1.config(bg = "green")
        bu5.config(bg = "green")
        bu9.config(bg = "green")
        fim_ovo()

    elif  bu3["text"] == "🥚" and bu5["text"] == "🥚" and bu7["text"] == "🥚":
        bu3.config(bg = "green")
        bu5.config(bg = "green")
        bu7.config(bg = "green")
        fim_ovo()
    
    elif bu1["text"] == "🥚" and bu4["text"] == "🥚" and bu7["text"] == "🥚":
        bu1.config(bg = "green")
        bu4.config(bg = "green")
        bu7.config(bg = "green")
        fim_ovo()

    if count == 9  and eggWon == False:
        acabador()


def bu_click(bu):
    global clicked, count

    if bu["text"] == " " and clicked == True:
        bu["text"] = "👨"
        clicked = False
        count += 1
        checkH()
        play_sound()
        

    elif bu["text"] == " " and clicked == False:
        bu["text"] = "🥚"
        clicked = True
        count += 1
        checkO()
        play_sound()
        

# melhorar esta função dexiando mais simples e sem tantas repetições
def reset():   
    global bu1, bu2, bu3, bu4, bu5, bu6, bu7, bu8, bu9
    global clicked, count
    clicked = True
    count = 0

    bu1 = Button(jogo, text=" ", font=("Comic Sans MS", 32), height=2, width=6, bg="SystemButtonFace", command=lambda: bu_click(bu1))
    bu2 = Button(jogo, text=" ", font=("Comic Sans MS", 32), height=2, width=6, bg="SystemButtonFace", command=lambda: bu_click(bu2))
    bu3 = Button(jogo, text=" ", font=("Comic Sans MS", 32), height=2, width=6, bg="SystemButtonFace", command=lambda: bu_click(bu3))

    bu4 = Button(jogo, text=" ", font=("Comic Sans MS", 32), height=2, width=6, bg="SystemButtonFace", command=lambda: bu_click(bu4))
    bu5 = Button(jogo, text=" ", font=("Comic Sans MS", 32), height=2, width=6, bg="SystemButtonFace", command=lambda: bu_click(bu5))
    bu6 = Button(jogo, text=" ", font=("Comic Sans MS", 32), height=2, width=6, bg="SystemButtonFace", command=lambda: bu_click(bu6))

    bu7 = Button(jogo, text=" ", font=("Comic Sans MS", 32), height=2, width=6, bg="SystemButtonFace", command=lambda: bu_click(bu7))
    bu8 = Button(jogo, text=" ", font=("Comic Sans MS", 32), height=2, width=6, bg="SystemButtonFace", command=lambda: bu_click(bu8))
    bu9 = Button(jogo, text=" ", font=("Comic Sans MS", 32), height=2, width=6, bg="SystemButtonFace", command=lambda: bu_click(bu9))

    bu1.grid(row=0, column=0)
    bu2.grid(row=0, column=1)
    bu3.grid(row=0, column=2)

    bu4.grid(row=1, column=0)
    bu5.grid(row=1, column=1)
    bu6.grid(row=1, column=2)

    bu7.grid(row=2, column=0)
    bu8.grid(row=2, column=1)
    bu9.grid(row=2, column=2)

pontT = pontH, pontO

def plac():
    messagebox.showinfo(f"👨/🥚", pontT)

EggMenu = Menu(jogo)
jogo.config(menu=EggMenu)

Eggptions = Menu(EggMenu, tearoff=False)
EggMenu.add_cascade(label="Ovopções", menu=Eggptions)
Eggptions.add_command(label= "Resetar Predação", command=reset)
Eggptions.add_command(label= "HomoPlacar", command=plac)

reset()

jogo.mainloop()