def get_valid_float(prompt):
    """ Prompt user until a valid float is entered. """
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("Error: Invalid input format. Please enter a number.")


def get_valid_index(prompt, max_index):
    """ Prompt user until a valid index is entered. """
    while True:
        try:
            value = int(input(prompt))
            if 1 <= value <= max_index:
                return value - 1
            else:
                print(f"Error: Please enter a number between 1 and {max_index}.")
        except ValueError:
            print("Error: Invalid input. Please enter an integer number.")
