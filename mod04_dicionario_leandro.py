'''





'''

prato_dia = {

    "Segunda-Feira": "Virada a Paulista",
    "Terça-Feira": "Strogonoff",
    "Quarta-Feira": "Bife a parmegiana",
    "Quinta-feira": "Frango à Passarinho",
    "Sexta-Feira": "Peixe frito",
    "Sábado": "Feojoada",
    "Domingo": "Churrasco"
}

dia_escolhido = input("Digite um dia da semana para saber o menu: ").lower()

if dia_escolhido in prato_dia:
    comida = prato_dia[dia_escolhido]
    print(f"O prato do dia {dia_escolhido} é: {comida}")
else:
    print("Dia inválido. Por favor, digite um dia da semana válido.")
