import requests
from tkinter import *  


def pegar_cotacoes():
    requisicao = requests.get("https://economia.awesomeapi.com.br/last/USD-BRL,BTC-BRL,SOL-BRL,ETH-BRL")
    requisicao_usd = requests.get("https://economia.awesomeapi.com.br/last/BRL-USD,BTC-USD,SOL-USD,ETH-USD")

    requisicao_dic = requisicao.json()
    requisicao_dic_usd = requisicao_usd.json()  

    cotacao_dolar_brl = requisicao_dic['USDBRL']['bid']
    cotacao_btc_brl = requisicao_dic['BTCBRL']['bid']
    cotacao_sol_brl = requisicao_dic['SOLBRL']['bid']
    cotacao_eth_brl = requisicao_dic['ETHBRL']['bid']
    cotacao_brl_dolar = requisicao_dic_usd['BRLUSD']['bid']
    cotacao_btc_usd = requisicao_dic_usd['BTCUSD']['bid']
    cotacao_sol_usd = requisicao_dic_usd['SOLUSD']['bid']
    cotacao_eth_usd = requisicao_dic_usd['ETHUSD']['bid']

    texto = f'''
    Fiat quote: 
    USD in BRL -> {cotacao_dolar_brl}
    BRL in USD -> {cotacao_brl_dolar}

    Crypto in USD:
    BTC -> {cotacao_btc_usd}
    SOL -> {cotacao_sol_usd}
    ETH -> {cotacao_eth_usd}

    Crypto in BRL:
    BTC -> {cotacao_btc_brl}
    SOL -> {cotacao_sol_brl}
    ETH -> {cotacao_eth_brl}'''

    texto_cotacoes["text"] = texto

janela = Tk()

janela.title("#BTCOnly")
textoOrientacao = Label(janela, text="Current quote USD-BTC-SOL-ETH")
textoOrientacao.grid(column=0, row=0)

botao = Button(janela, text="Display prices", command=pegar_cotacoes)
botao.grid(column=0, row=1)

texto_cotacoes = Label(janela, text="")
texto_cotacoes.grid(column=0, row=2)

janela.mainloop()








