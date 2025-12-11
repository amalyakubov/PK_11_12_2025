START_CHAR_INDEX = 32
CHAR_PARTITION_LENGTH = 94


def decrypt(txt: str, n: int) -> str:
    char_list: list[str] = list()
    for char in txt:
        corresponding_char_ordinal = (
            ord(char) - n - START_CHAR_INDEX
        ) % CHAR_PARTITION_LENGTH + START_CHAR_INDEX
        corresponding_char = chr(corresponding_char_ordinal)
        char_list.append(corresponding_char)

    return "".join(char_list)


def encrypt(txt: str, n: int) -> str:
    char_list: list[str] = list()
    for char in txt:
        corresponding_char_ordinal = (
            ord(char) + n - START_CHAR_INDEX
        ) % CHAR_PARTITION_LENGTH + START_CHAR_INDEX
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

    print("\nWybierz opcje: ")
    print("(b) Wroc do menu")
    print("(q) Wyjdz")
    option_2 = input()
    match option_2.strip().lower():
        case "b":
            program()
        case "q":
            return


def main():
    program()


if __name__ == "__main__":
    main()
