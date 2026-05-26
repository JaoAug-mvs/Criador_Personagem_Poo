from personagens import Guerreiro, Mago, Arqueiro

if __name__ == "__main__":
    lista_personagens = []
    continuar = True

    print("=== Sistema Interativo de Criação de Personagens ===")

    while continuar:
        print("\n--- MENU PRINCIPAL ---")
        print("1 - Criar Guerreiro")
        print("2 - Criar Mago")
        print("3 - Criar Arqueiro")
        print("4 - Listar Equipe e Testar Ataques")
        print("5 - Sair")

        opcao = input("Escolha uma opção (1-5): ")

        if opcao in ['1', '2', '3']:
            nome = input("Digite o nome do personagem: ")
            
            # BLOCO DE PROTEÇÃO: Tenta converter tudo para número. 
            # Se der erro, ele pula para o 'except' lá embaixo.
            try:
                nivel = int(input(f"Qual o nível de {nome}? (Digite apenas números): "))
                vida = int(input(f"Qual a vida inicial de {nome}? (Digite apenas números): "))
                novo_personagem = None

                if opcao == '1':
                    forca = int(input(f"Qual a força de {nome}?: "))
                    novo_personagem = Guerreiro(nome, nivel, vida, forca)
                    
                elif opcao == '2':
                    mana = int(input(f"Qual a mana de {nome}?: "))
                    novo_personagem = Mago(nome, nivel, vida, mana)
                    
                elif opcao == '3':
                    precisao = int(input(f"Qual a precisão de {nome}?: "))
                    novo_personagem = Arqueiro(nome, nivel, vida, precisao)

                if novo_personagem is not None:
                    lista_personagens.append(novo_personagem)
                    print(f"\n>>> Sucesso! {nome} foi adicionado à sua equipe!")

            except ValueError:
                # Se o usuário digitar letra em vez de número, o programa avisa em vez de quebrar!
                print("\n[ERRO] Você digitou uma letra ou texto vazio onde deveria ser um número! A criação foi cancelada. Tente novamente.")

        elif opcao == '4':
            if len(lista_personagens) == 0:
                print("\nSua equipe está vazia! Crie alguns personagens primeiro.")
            else:
                print("\n=== EQUIPE E ATAQUES ===")
                for p in lista_personagens:
                    p.mostrar_status()
                    p.atacar()
                    print("-" * 25)

        elif opcao == '5':
            print("\nEncerrando o sistema. Até a próxima aventura!")
            continuar = False
            
        else:
            print("\nOpção inválida! Por favor, digite um número de 1 a 5.")