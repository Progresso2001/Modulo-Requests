import requests

#crinado meu proprio database no firebase para integrar com requests

#usando o metodo get():obter infromações 

resposta=requests.get('https://test2joaquimresquest-default-rtdb.firebaseio.com/.json')

print(resposta)
# print(resposta.json())

#usando o metodo post() : enviar informaçãoes

informacao='{"Nome":"Pedro", "Cidade":"Lisboa", "Idade":"37", "Clube":"Real Madrid"}'
resposta=requests.post('https://test2joaquimresquest-default-rtdb.firebaseio.com/.json', data=informacao)

print(resposta)
print(resposta.json())

#usando o metodo patch() :Atualizar informações

informacao='{"Nome":"Correia", "Sobrenome":"Miguel", "Idade":"74", "Profissao":"Professor", "Cidade":"Lunda sul"}'
resposta=requests.patch('https://test2joaquimresquest-default-rtdb.firebaseio.com/-Oc6BK4nokGnNwxHPaD6.json', data=informacao)

print(resposta)
print(resposta.json())

#usando o metdo delete() :Apagrr dados 

# resposta=requests.delete('https://test2joaquimresquest-default-rtdb.firebaseio.com/2.json')

print(resposta)
print(resposta.json())



