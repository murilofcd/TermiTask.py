from agenda import (
    adicionar_compromissos,
    listar_compromissos,
    remove_compromisso,
    compromissos
)

def menu():
    print("\n===== AGENDA =====")
    print("1 - Adicionar compromisso")
    print("2 - Listar todos compromissos")
    print("3 - Listar compromissos futuros")
    print("4 - Remover compromisso")
    print("0 - Sair")


def main():
    while True:
        menu()

        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
            print("Opção inválida, digite um número.")
            continue

        if opcao == 1:
            adicionar_compromissos()

        elif opcao == 2:
            listar_compromissos(apenas_futuros=False)

        elif opcao == 3:
            listar_compromissos(apenas_futuros=True)

        elif opcao == 4:
            print("\n===== ESCOLHA O ID =====\n")
            listar_compromissos(apenas_futuros=False)
            print('')
            remove_compromisso()


        elif opcao == 0:
            print("Saindo da agenda...")
            break

        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
