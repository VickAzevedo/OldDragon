class Personagem:
 
 def __init__(self, nome, atributos, estilo):
    self.nome = nome
    self.atributos = atributos
    self.estilo = estilo

 def exibir_ficha(self):
    print("\n" + "="*35)
    print(f" FICHA DO PERSONAGEM: {self.nome.upper()}")
    print(f" Estilo de geração: {self.estilo}")
    print("-"*35)
    total = 0
    for atributo, valor in self.atributos.items():
     print(f"{atributo:<15}: {valor}")
    total += valor
    print("-"*35)
    print(f" Total de pontos: {total}")
    print("="*35)

 def salvar_em_arquivo(self):
    nome_arquivo = f"ficha_{self.nome.lower()}.txt"
    with open(nome_arquivo, "w", encoding="utf-8") as f:
     f.write(f"FICHA DE PERSONAGEM: {self.nome}\n")
     f.write(f"Estilo: {self.estilo}\n\n")
    for atributo, valor in self.atributos.items():
     f.write(f"{atributo}: {valor}\n")
    print(f"\nFicha salva em '{nome_arquivo}' com sucesso!")
