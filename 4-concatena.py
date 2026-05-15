name = input('Digite o nome do jogo:\n')
yearLaunch = int(input('Digite o ano de lançamento do jogo:\n'))
gamePrice = float(input('Digite o preço do jogo:\n'))
planIncluded = input('O jogo está incluso no plano de assinatura?\n')

print("## Dados do Jogo ##")
print("-------------------")
# Alternativa 1
# print("Nome do jogo: ", name)
# print("Ano do lançamento: ", yearLaunch)
# print("Preço do jogo: ", gamePrice)
# print("Está incluso no plano? ", planIncluded)

# Alternativa 2
# print("Nome do jogo:", name, 
#       "\nAno de lançamento:", yearLaunch,
#         "\nPreço do jogo:", gamePrice,
#             "\nEstá incluso no plano?", planIncluded)

# Alternativa 3
print(f"Nome do jogo: {name} \nAno de lançamento: {yearLaunch} \nPreço do jogo: {gamePrice} \nEstá incluso no plano? {planIncluded}")