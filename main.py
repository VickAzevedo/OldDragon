from atributos import GeradorAtributos
from personagem import Personagem

def escolher_estilo():
    while True:
        print("\nEscolha o estilo de geração:")
        print("1 - Clássico (3d6)")
        print("2 - Aventureiro (4d6, descarta o menor)")
        print("3 - Heróico (2d6 + 6)")
        try:
            opcao = int(input("> "))
            if opcao in [1, 2, 3]:
                return opcao
            else:
                print("Opção inválida. Escolha 1, 2 ou 3.")
        except ValueError:
            print("Digite apenas números!")

def criar_personagem(gerador):
    nome = input("\nDigite o nome do personagem: ")
    estilo = escolher_estilo()

    if estilo == 1:
        atributos = gerador.gerar_classico()
        tipo = "Clássico (3d6)"
    elif estilo == 2:
        atributos = gerador.gerar_aventureiro()
        tipo = "Aventureiro (4d6, descarta o menor)"
    else:
        atributos = gerador.gerar_heroico()
        tipo = "Heróico (2d6 + 6)"

    personagem = Personagem(nome, atributos, tipo)
    personagem.exibir_ficha()

    salvar = input("\nDeseja salvar a ficha em arquivo? (s/n): ").lower()
    if salvar == "s":
        personagem.salvar_em_arquivo()

    return personagem

def main():
    gerador = GeradorAtributos()
    personagens = []

    while True:
        print("\n=== MENU PRINCIPAL ===")
        print("1 - Criar novo personagem")
        print("2 - Listar personagens criados")
        print("3 - Sair")

        opcao = input("> ")

        if opcao == "1":
            p = criar_personagem(gerador)
            personagens.append(p)
        elif opcao == "2":
            if not personagens:
                print("\nNenhum personagem criado ainda.")
            else:
                print("\n=== PERSONAGENS CRIADOS ===")
                for p in personagens:
                    print(f"- {p.nome} ({p.estilo})")
        elif opcao == "3":
            print("\nEncerrando o programa... até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()
