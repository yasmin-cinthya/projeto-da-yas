pilha = []
print(print)
#[exibe [] ]

pilha = []
pilha.append(10)
pilha.append(40)
pilha.append(70)
pilha.append(100)
removido = pilha.pop()
print(removido)
print(pilha) 
#vai remover o ultimo, e exibir a sequencia sem ele, normalmente exibe de tras para frente 

pilha = []
pilha.append(10)
pilha.append(40)
pilha.append(70)
pilha.append(100)
removido = pilha.pop()
print(removido)
print(pilha)
[10, 40, 70]

pilha = []
pilha.append(10)
pilha.append(13)
pilha.append(45)
pilha.append(100)
pilha.pop(0)
print(pilha)
#para remover o item 1, se fosse -1 apareceria 100, pq da uma volta aparece de atraz para frente
#comeca do 0, primeiro numero POP PARA REMOVER 

def mostrar_pilha(p):
    print("mostrando a pilha", p)

def adicionar_elemento(p, elemento):
    p.append(elemento)
    print(f"Elemento {elemento} adicionado")
pilha = []
adicionar_elemento(pilha, 1)
adicionar_elemento(pilha, 2)
adicionar_elemento(pilha, 3)
mostrar_pilha(pilha) 
#adicionar elementos a lista, utilizando funçao

pilha = [] #tratamento de ecessao (erro) funciona como if e else entre aspas
try:
    pilha.pop()
    print("item removido, funcionou")
except IndexError:
    print("erro, lista vazia")
    # se tiver algo nos coxetes [] vai tirar o item funncionou, se nao tiver nada aparece o erro 
    #se nao tem nada em um aparece o outro

     
    
