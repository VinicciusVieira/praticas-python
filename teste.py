from datetime import datetime

# Listas para armazenar os dados
clientes = []
bairros = []
distancias = []
valores = []
classificacoes = []

# Função para classificar a entrega
def classificar_entrega(distancia):
    if distancia <= 3:
        return "Curta"
    elif distancia <= 7:
        return "Média"
    else:
        return "Longa"

print("=== SISTEMA DE CONTROLE DE ENTREGAS ===")

while True:
    nome = input("\nNome do cliente (ou 'fim' para encerrar): ")

    if nome.lower() == "fim":
        break

    bairro = input("Bairro da entrega: ")
    distancia = float(input("Distância da entrega (km): "))
    valor = float(input("Valor da entrega: R$ "))

    tipo = classificar_entrega(distancia)

    # Armazenando nas listas
    clientes.append(nome)
    bairros.append(bairro)
    distancias.append(distancia)
    valores.append(valor)
    classificacoes.append(tipo)

# Verifica se houve entregas cadastradas
if len(clientes) > 0:
    total_entregas = len(clientes)
    total_faturado = sum(valores)
    maior_valor = max(valores)
    maior_distancia = max(distancias)

    indice_mais_cara = valores.index(maior_valor)
    indice_mais_distante = distancias.index(maior_distancia)

    print("\n=== RESUMO DO DIA ===")
    print(f"Total de entregas realizadas: {total_entregas}")
    print(f"Total faturado no dia: R$ {total_faturado:.2f}")
    print(f"Entrega mais cara: {clientes[indice_mais_cara]} - R$ {maior_valor:.2f}")
    print(f"Entrega mais distante: {clientes[indice_mais_distante]} - {maior_distancia:.1f} km")

    # Gerando relatório TXT
    with open("relatorio_entregas.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write("RELATÓRIO DE ENTREGAS\n")
        arquivo.write(f"Data: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n\n")

        for i in range(len(clientes)):
            arquivo.write(f"Cliente: {clientes[i]}\n")
            arquivo.write(f"Bairro: {bairros[i]}\n")
            arquivo.write(f"Distância: {distancias[i]:.1f} km\n")
            arquivo.write(f"Valor: R$ {valores[i]:.2f}\n")
            arquivo.write(f"Tipo: {classificacoes[i]}\n")
            arquivo.write("-" * 30 + "\n")

        arquivo.write(f"\nTotal de entregas: {total_entregas}\n")
        arquivo.write(f"Total faturado: R$ {total_faturado:.2f}\n")
        arquivo.write(f"Entrega mais cara: R$ {maior_valor:.2f}\n")
        arquivo.write(f"Entrega mais distante: {maior_distancia:.1f} km\n")
        arquivo.write("=" * 40 + "\n\n")

    print("\nRelatório gerado com sucesso em 'relatorio_entregas.txt'.")

else:
    print("\nNenhuma entrega foi cadastrada.")