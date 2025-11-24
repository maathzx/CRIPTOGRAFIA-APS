menu_options = {
    1: 'Criptografar',
    2: 'Descriptografar',
    3: 'Sair',
}

def print_menu():
    for key in menu_options.keys():
        print(key, ' - ', menu_options[key])

def encrypt(string):
    shift = 4
    cipher = ""
    for char in string:
        if char == " ":
            cipher = cipher + char
        elif char.isupper():
            cipher = cipher + chr((ord(char) + shift - 65) % 26 + 65)
        else:
            cipher = cipher + chr((ord(char) + shift - 97) % 26 + 97)
    return cipher

def decrypt(string):
    shift = 4
    cipher = ""
    for char in string:
        if char == " ":
            cipher = cipher + char
        elif char.isupper():
            cipher = cipher + chr((ord(char) - shift - 65) % 26 + 65)
        else:
            cipher = cipher + chr((ord(char) - shift - 97) % 26 + 97)
    return cipher

if __name__ == "__main__":
    while(True):
        print_menu()
        option = ""
        try:
            option = int(input('Escolha uma opcao: \n'))
        except:
            print('Se deseja Criptografar(1), Descriptografar(2) ou Sair (3).')

        if option == 1:
            text = input('Insira seu texto aqui: \n')
            print('Texto encriptado: ', encrypt(text))
        elif option == 2:
            text = input('Insira seu texto aqui: \n')
            print('Texto Descriptado: ', decrypt(text))
        elif option == 3:
            exit()
        else:
            print('Inválido, por favor indique uma opcao de 1 a 3.')