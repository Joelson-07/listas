nome=['joão','jose','maria']
saldo=[300, 300, 900]
for i in range(len(nome) and len(saldo)):
    print("o saldo de",nome[i] ,"é de:",saldo[i])
saldo[0]+=50
print(saldo)
saldo[-1]-=200
print(saldo)
nome.append('Joana')
saldo.append(100)
for o in range(len(nome) and len(saldo)):
    print("o saldo de",nome[o] ,"é de:",saldo[o])

maior=max(saldo)    
print('o maior valor da lista é',maior)
menor=min(saldo)
print('o menor valor da lista é:',menor)