import random
from datetime import date, timedelta


def random_date():
    start = date(1900, 1, 1)
    end = date(2100, 12, 31)

    days = (end - start).days
    random_days = random.randint(0, days)

    return start + timedelta(days=random_days)


def main():
    days_en = [
        "sunday",
        "monday",
        "tuesday",
        "wednesday",
        "thursday",
        "friday",
        "saturday"
    ]

    days_pt = [
        "domingo",
        "segunda",
        "terça",
        "quarta",
        "quinta",
        "sexta",
        "sábado"
    ]

    while True:
        language = input("Choose language / Escolha o idioma (en/pt): ").lower()

        if language in ["en", "pt"]:
            break

        print("Invalid option!")

    if language == "pt":
        days = days_pt

        print("\nTreinador do Algoritmo Doomsday de Conway\n")
        print("Pressione Ctrl+C para sair a qualquer momento\n")
        print("Pressione Enter para começar\n")
    else:
        days = days_en

        print("\nConway Doomsday Algorithm Trainer\n")
        print("Press Ctrl+C to exit at any time\n")
        print("Press Enter to start\n")

    input()

    while True:
        rand_date = random_date()
        weekday = rand_date.isoweekday() % 7

        print(rand_date.strftime("%d/%m/%Y"))

        while True:
            try:
                if language == "pt":
                    answer = int(input("Dia da semana (0-6): "))
                else:
                    answer = int(input("Day of the week (0-6): "))

                if 0 <= answer <= 6:
                    break

                if language == "pt":
                    print("Digite um número entre 0 e 6!")
                else:
                    print("Type a number between 0 and 6!")

            except ValueError:
                if language == "pt":
                    print("Digite apenas números! (0-6)\n")
                else:
                    print("Type only numbers! (0-6)\n")

        if answer == weekday:
            if language == "pt":
                print("Acertou! " + days[weekday])
            else:
                print("You got it right! " + days[weekday])
        else:
            if language == "pt":
                print("Errou! O dia era " + days[weekday])
            else:
                print("You got it wrong! The weekday was " + days[weekday])

if __name__ == "__main__": main()