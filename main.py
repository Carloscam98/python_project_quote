import requests
import tkinter as tk

def pegar_cotacoes():
    try:
        # 1. Buscando os dados em tempo real
        requisicao = requests.get("https://economia.awesomeapi.com.br/last/USD-BRL,BTC-BRL,SOL-BRL,ETH-BRL")
        requisicao_usd = requests.get("https://economia.awesomeapi.com.br/last/BRL-USD,BTC-USD,SOL-USD,ETH-USD")

        # 2. Convertendo para dicionários Python
        res_brl = requisicao.json()
        res_usd = requisicao_usd.json()  

        # 3. Montando o texto com Unicode e Emojis
        # Usei \u20bf para o símbolo do Bitcoin e \U0001F4B5 para a nota de dólar
        texto = f'''
    \U0001F4B5 Fiat quote: 
    USD in BRL -> R$ {float(res_brl['USDBRL']['bid']):.2f}
    BRL in USD -> $ {float(res_usd['BRLUSD']['bid']):.2f}

    \u20bf Crypto in USD:
    BTC -> $ {float(res_usd['BTCUSD']['bid']):.2f}
    SOL -> $ {float(res_usd['SOLUSD']['bid']):.2f}
    ETH -> $ {float(res_usd['ETHUSD']['bid']):.2f}

    \u20bf Crypto in BRL:
    BTC -> R$ {float(res_brl['BTCBRL']['bid']):.2f}
    SOL -> R$ {float(res_brl['SOLBRL']['bid']):.2f}
    ETH -> R$ {float(res_brl['ETHBRL']['bid']):.2f}'''

        # 4. Atualizando o componente da interface
        texto_cotacoes["text"] = texto
        
        # Feedback visual de sucesso (opcional)
        texto_orientacao.config(text="✅ Prices Updated!", fg="#4CAF50")
        
    except Exception as e:
        texto_cotacoes["text"] = "⚠️ Connection Error. Try again."

# --- Configuração da Interface ---
janela = tk.Tk()
janela.title("USD-BTC-SOL-ETH")
cor_fundo = "#242424"
cor_texto = "#FFFFFF"
janela.configure(bg=cor_fundo)

# Título
texto_orientacao = tk.Label(janela, text="\U0001F4B8 Current Quote \U0001F4B8", 
                            bg=cor_fundo, fg=cor_texto, font=("Arial", 12, "bold"))
texto_orientacao.grid(column=0, row=0, padx=80, pady=40)

# Botão - Toda vez que clicado, chama a função 'pegar_cotacoes'
botao = tk.Button(janela, text="Click to update", command=pegar_cotacoes,
                  bg="#4CAF50", fg="white", relief="flat", font=("Arial", 10, "bold"))
botao.grid(column=0, row=1, pady=10)

# Área de exibição das cotações
texto_cotacoes = tk.Label(janela, text=" \U0001F911 " * 8, 
                          bg=cor_fundo, fg="#FF6600", justify="left", font=("Consolas", 10))
texto_cotacoes.grid(column=0, row=2, padx=0, pady=10)

janela.mainloop()