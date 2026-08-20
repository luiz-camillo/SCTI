

#tupla de produto com: nome, preço, categoria, qtd_estoque
produtos = [
    ("Batedeira", 150, "Eletrodoméstico", 35),
    ("Geladeira", 3499.99, "Eletrodoméstico", 15),
    ("Bicicleta", 7950.50, "Esportes", 45),
    ("Notebook", 4599.50, "Eletrônico", 59),
    ("Mouse Gamer", 750.25, "Eletrônico", 120)
]

produtos.append(("Microondas", 570.99, "Eletrodoméstico", 45))

p7 = ("Forno Elétrico", 240.99, "Eletrodoméstico", 80)

produtos.append(p7)




for nome, preco, categoria, qtd_estoque in produtos:
    print(f"Produto: {nome} | Preço: R$ {preco:.2f}")

print("\nFim do programa")