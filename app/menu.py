class Menu:
    def __init__(self, options):
        self.options = options

    def display(self):
        print("Menu:")
        for index, option in enumerate(self.options, start=1):
            print(f"{index}. {option}")

    def get_user_choice(self):
        while True:
            try:
                choice = int(input("Selecione uma opcao: "))
                if 1 <= choice <= len(self.options):
                    return choice
                else:
                    print(f"Por favor informe um numero entre 1 e {len(self.options)}.")
            except ValueError:
                print("Entrada invalida. Digite um numero.")
