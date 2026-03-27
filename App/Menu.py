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
                choice = int(input("Enter your choice: "))
                if 1 <= choice <= len(self.options):
                    return choice
                else:
                    print(f"Please enter a number between 1 and {len(self.options)}.")
            except ValueError:
                print("Invalid input. Please enter a number.")
