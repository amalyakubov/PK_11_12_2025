def decrypt(txt: str, n: int) -> str:
    char_list: list[str] = list()
    for char in txt:
        corresponding_char_ordinal = (
            ord(char.lower()) - n
        )  # doesn't wrap around the alphabet
        corresponding_char = chr(corresponding_char_ordinal)
        char_list.append(corresponding_char)

    return "".join(char_list)


def encrypt(txt: str, n: int) -> str:
    char_list: list[str] = list()
    for char in txt:
        corresponding_char_ordinal = (
            ord(char.lower()) + n
        )  # doesn't wrap around the alphabet
        corresponding_char = chr(corresponding_char_ordinal)
        char_list.append(corresponding_char)

    return "".join(char_list)


def program():
    tekst = input("Wpisz tekst:")
    print(f"Wpisano tekst:{tekst}")
    print("Wybierz opcje: ")
    print("1. Zaszyfruj tekst")
    print("2. Odszyfruj tekst")
    option = input()

    match option.strip():
        case "1":
            n = input("Wpisz liczbe: ")
            print(encrypt(tekst, int(n)))
        case "2":
            n = input("Wpisz liczbe: ")
            print(decrypt(tekst, int(n)))
        case _:
            print("Wybrano niepoprawna opcje. Prosze wybrac ponownie")


def main():
    program()


main()
