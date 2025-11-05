print("banana")
print("maçã")


fruta = input("Escolha a fruta: ")

match fruta:
  case "maçã":
    print("é uma maçã")
  case "banana":
    print("é uma banana")
  case _:
    print("escolha errada - é outra fruta")
