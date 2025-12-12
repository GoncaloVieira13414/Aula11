from random import randint

num_secret= randint(1,10)
pergunta = int(input("Introduz aqui: "))
jogadas=0

while pergunta != num_secret:
    print()
    pergunta = int(input("Introduz aqui: "))

    if pergunta <= num_secret:
        print(f"\nPalpite: {pergunta}. O número é menor!")

    elif pergunta >= num_secret:
        print(f"\nPalpite: {pergunta}. O número é maior!")

    elif pergunta == num_secret:
        print(f"\nPalpite: {pergunta}. O número secreto é este!")
        break

print("\nParabéns!")