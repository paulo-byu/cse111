import math
import tkinter as tk
from tkinter import Frame, Label, Button
from entrada_numero import EntradaInteiro, EntradaDecimal

def main():
    raiz = tk.Tk()

    frm_principal = Frame(raiz)
    frm_principal.master.title("Volume do Pneu")
    frm_principal.pack(padx=4, pady=3, fill=tk.BOTH, expand=1)

    preencher_janela_principal(frm_principal)

    raiz.mainloop()

def calcular_volume_pneu(largura, proporcao, diametro):
    volume = (math.pi * largura ** 2 * proporcao * (largura * proporcao + 2540 * diametro)) / 10000000000
    return volume

def preencher_janela_principal(frm_principal):
    rot_largura = Label(frm_principal, text="Largura (80 - 300): ")
    rot_proporcao = Label(frm_principal, text="Proporção (30 - 90): ")
    rot_diametro = Label(frm_principal, text="Diâmetro (7 - 30): ")
    rot_volume = Label(frm_principal, text="Volume: ")

    ent_largura = EntradaInteiro(frm_principal, width=5, limite_minimo=80, limite_maximo=300)
    ent_proporcao = EntradaInteiro(frm_principal, width=5, limite_minimo=30, limite_maximo=90)
    ent_diametro = EntradaDecimal(frm_principal, width=5, limite_minimo=7, limite_maximo=30)

    rot_resultado_volume = Label(frm_principal, width=6, anchor="e")

    rot_unidade_largura = Label(frm_principal, text="milímetros")
    rot_unidade_diametro = Label(frm_principal, text="polegadas")
    rot_unidade_volume = Label(frm_principal, text="Litros")

    btn_limpar = Button(frm_principal, text="Limpar")

    rot_largura.grid(row=0, column=0, padx=3, pady=2, sticky="e")
    ent_largura.grid(row=0, column=1, padx=3, pady=2, sticky="w")
    rot_unidade_largura.grid(row=0, column=2, padx=0, pady=2, sticky="w")

    rot_proporcao.grid(row=1, column=0, padx=3, pady=2, sticky="e")
    ent_proporcao.grid(row=1, column=1, padx=3, pady=2, sticky="w")

    rot_diametro.grid(row=2, column=0, padx=3, pady=2, sticky="e")
    ent_diametro.grid(row=2, column=1, padx=3, pady=2, sticky="w")
    rot_unidade_diametro.grid(row=2, column=2, padx=0, pady=2, sticky="w")

    rot_volume.grid(row=3, column=0, padx=3, pady=2, sticky="e")
    rot_resultado_volume.grid(row=3, column=1, padx=3, pady=2, sticky="w")
    rot_unidade_volume.grid(row=3, column=2, padx=0, pady=2, sticky="w")
    btn_limpar.grid(row=3, column=3, padx=3, pady=2)
    
    def calcular(evento):
        try:
            largura = ent_largura.obter()
            proporcao = ent_proporcao.obter()
            diametro = ent_diametro.obter()

            volume = calcular_volume_pneu(largura, proporcao, diametro)

            rot_resultado_volume.config(text=f"{volume:.2f}")

        except ValueError:
            rot_resultado_volume.config(text="")

    def limpar():
        btn_limpar.focus()
        ent_largura.limpar()
        ent_proporcao.limpar()
        ent_diametro.limpar()
        rot_resultado_volume.config(text="")
        ent_largura.focus()


    ent_largura.bind("<KeyRelease>", calcular)
    ent_proporcao.bind("<KeyRelease>", calcular)
    ent_diametro.bind("<KeyRelease>", calcular)
    
    btn_limpar.config(command=limpar)

    ent_largura.focus()

if __name__ == "__main__":
    main()
