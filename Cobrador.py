#Bibliotecas:
import csv
import urllib.parse
import webbrowser
import time

#Configuração base de mensagens:
print("-----INICIANDO-----")
print("Lendo lista de devedores...")
print("-" * 30)

try:
    #Abrindo o arquivo csv:
    with open('devedores.csv', 'r', encoding='utf-8') as arquivo:
        leitor = csv.DictReader(arquivo, delimiter=';')

        contador = 0
        for linha in leitor:
            nome = linha['Nome']
            telefone = linha['Telefone']
            valor = linha['Valor']
            vencimento = linha['Vencimento']

            mensagem_final = modelo_mensagem.format(
                nome=nome,
                valor=valor,
                vencimento=vencimento
            )

        texto_codificado = urllib.parse.quote(mensagem_final)
        link_zap = f"https://wa.me/{telefone}?text={texto_codificado}"

        print(f"✅ Processado: {nome}")
        print(f"🔗 Link gerado: {link_zap}")
        print("-" * 30)

        contador += 1

    print(f"\nSucesso! {contador} cobranças geradas.")

#Tratamento de erros:
except FileNotFoundError:
    print("❌ Erro: Arquivo 'devedores.csv' não encontrado.")
    print("Crie o arquivo na mesma pasta do script!")