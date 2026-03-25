from os import system
from datetime import datetime, timedelta

def formata_valor(valor):
    return f'R${valor:_.2f}'.replace('.','.').replace('_','.')

system('cls')


try:
    Tipo = str(input('Escolha o Tipo de Investimento (CDB ou LCI): '))
    capital = int(input('Digite o Valor do Capital: '))
    taxa = float(input('Digite a taxa de juros mensal (em %): '))
    prazo = int(input('Digite o número de meses: '))
    montante = capital * (1 + taxa/100)**prazo
    hoje = datetime.now()
    vencimento = hoje + timedelta(days=30*prazo)
    input('\n Pressione Enter para calcular o montante...')


except ValueError:
    print('\nEntrada Inválida!\nInsira valores numéricos para o capital, taxa de juros e meses...')


else:
    print('\nResumo do investimento:' )
    print(f'Tipo de investimento: {Tipo}')
    print(f'Capital inicial {formata_valor(capital)}')
    print(f'Taxa de juros: {taxa}%')
    print(f'Prazo: {prazo} meses')
    print(f'Montante: {formata_valor(montante)}')
    print(f'\nDatas:')
    print(f'Aplicação: {hoje.strftime("%d/%m/%Y")}')
    print(f'Vencimento: {vencimento.strftime("%d/%m/%Y")}')

input('\nPressione Enter para sair...')