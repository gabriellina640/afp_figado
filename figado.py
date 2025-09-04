import numpy as np
import tkinter as tk
from tkinter import messagebox


#Slope (inclinação) = covariância(x, y) ÷ variância(x)

#Intercept (intercepto) = média(y) − slope × média(x)

#Predict (previsão) = intercept + slope × x



class LinearRegression:
    def __init__(self, x, y):                                                        
        self.x = np.array(x)
        self.y = np.array(y)
        self.slope, self.intercept = self.__calcular_parametros()

    def __calcular_parametros(self):
        if len(self.x) < 2:
            return 0, self.y[-1]  # tirando tendencia com valor 1
        A = np.vstack([self.x, np.ones(len(self.x))]).T
        slope, intercept = np.linalg.lstsq(A, self.y, rcond=None)[0]
        return slope, intercept

    def previsao(self, proximo_periodo):
        return self.intercept + self.slope * proximo_periodo

def classificar_risco(valor):
    # valores AFP em ng/mL
    if valor < 10:
        return "Baixo"
    elif valor < 20:
        return "Moderado"
    else:
        return "Alto"

def determinar_tendencia(slope):
    if slope > 0.2:  # sensibilidade do sistema como todo, cada alteração de >= a 0.2, ja influencia no sistema pra (subindo) ou (diminuindo)
        return "Subindo"
    elif slope < -0.2:
        return "Descendo"
    else:
        return "Estável"

def calcular_previsao():
    entrada = entry_exames.get()
    try:
        exames = [float(v) for v in entrada.split(",") if v.strip() != ""]
        if len(exames) == 0:
            messagebox.showerror("Erro", "Digite ao menos 1 valor.")
            return
    except ValueError:
        messagebox.showerror("Erro", "Digite apenas números separados por vírgula.")
        return

    x = list(range(1, len(exames)+1)) # x = list(range(1, len(exames)+1)) # faz uma lista x, len retorna o tanto de numeros em exames, e conforme vai adicionando exames, vai contando +1 em exames q é uma lista
    y = exames

    lr = LinearRegression(x, y)
    previsao_proximo = lr.previsao(len(exames)+1) # calcula a previsão para o próximo exame, seguindo a tendência dos exames já inseridos
    tendencia = determinar_tendencia(lr.slope)

    lista_exames.delete(0, tk.END)
    for i, v in enumerate(exames, start=1):
        lista_exames.insert(tk.END, f"Exame {i}: {v:.2f} ng/mL")

    label_previsao.config(text=f"Próximo exame previsto: {previsao_proximo:.2f} ng/mL")
    label_risco.config(text=f"Risco futuro: {risco}")
    label_tendencia.config(text=f"Tendência: {tendencia}")

# janelinha do  Tkinter
janela = tk.Tk()
janela.title("Previsão de AFP")
janela.geometry("450x400")

tk.Label(janela, text="Digite os valores de AFP separados por vírgula:", font=("Arial", 12)).pack(pady=5)
entry_exames = tk.Entry(janela, width=50)
entry_exames.pack(pady=5)

botao = tk.Button(janela, text="Calcular Previsão", command=calcular_previsao)
botao.pack(pady=10)

lista_exames = tk.Listbox(janela, width=50, height=10)
lista_exames.pack(pady=10)

label_previsao = tk.Label(janela, text="", font=("Arial", 12), fg="blue")
label_previsao.pack(pady=5)
label_risco = tk.Label(janela, text="", font=("Arial", 12), fg="red")
label_risco.pack(pady=5)
label_tendencia = tk.Label(janela, text="", font=("Arial", 12), fg="green")
label_tendencia.pack(pady=5)

janela.mainloop()
