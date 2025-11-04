import json

class Produto:
    def __init__(self, codigo, nome, quantidade, valor):
        self.codigo = codigo
        self.nome = nome
        self.quantidade = quantidade
        self.valor = valor

def detalhar(self):
    return self._dict_


def inserir(self): 

    with open('db/produtos.json') as file:
        lista = json.load(file)
except Exception:
lista = []
    
lista.append(self.detalhar())

with open('db/produtos.json', 'w') as file:
        json.dump(lista, file, ident=4)


        print('Registro cadastrado com sucesso')