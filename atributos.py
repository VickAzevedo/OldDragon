import random

class GeradorAtributos:
 
 def __init__(self):
  self.atributos = ["Força", "Destreza", "Constituição", "Inteligência", "Sabedoria", "Carisma"]
 def gerar_classico(self):
  return {a: sum(random.randint(1, 6) for _ in range(3)) for a in self.atributos}
 
 def gerar_aventureiro(self):
  resultado = {}
  for a in self.atributos:
   rolagens = [random.randint(1, 6) for _ in range(4)]
  rolagens.remove(min(rolagens))
  resultado[a] = sum(rolagens)
  return resultado
 
 def gerar_heroico(self):
  return {a: sum(random.randint(1, 6) for _ in range(2)) + 6 for a in self.atributos}
