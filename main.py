import os
from rsa_func import gerar_chaves, encriptar, decriptar, PRIVATE_KEY_FILE, PUBLIC_KEY_FILE, ENCRYPTED_FILE


def menu():
    while True:
        print("\n===== MENU RSA =====")
        print("1. Gerar novas chaves")
        print("2. Encriptar mensagem")
        print("3. Decriptar mensagem")
        print("4. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            gerar_chaves()

        elif opcao == "2":
            if not os.path.exists(PUBLIC_KEY_FILE):
                print("\nGere chaves primeiro.\n")
                continue

            mensagem = input("\nDigite a mensagem: ")
            ciphertext = encriptar(mensagem)

            with open(ENCRYPTED_FILE, "wb") as f:
                f.write(ciphertext)

            print("\n--- RESULTADO ---")
            print("Texto original:", mensagem)
            print("Texto encriptado (bytes):", ciphertext, "\n")

        elif opcao == "3":
            if not os.path.exists(PRIVATE_KEY_FILE) or not os.path.exists(ENCRYPTED_FILE):
                print("\nChaves ou mensagem encriptada não encontradas.\n")
                continue

            ciphertext = open(ENCRYPTED_FILE, "rb").read()
            try:
                texto = decriptar(ciphertext)
                print("\nRESULTADO ")
                print("Texto encriptado (bytes):", ciphertext)
                print("Texto decriptado:", texto, "\n")
            except Exception as e:
                print("\nErro ao decriptar:", e, "\n")

        elif opcao == "4":
            print("Tarefa finalizanda")
            break

        else:
            print("\ninválida!\n")


if __name__ == "__main__":
    menu()
