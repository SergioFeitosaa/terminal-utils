def exibir_titulo(titulo):
    print("=" * 40)
    print(titulo)
    print("=" * 40)


def calcular_media(n1, n2, n3):
    return (n1 + n2 + n3) / 3


def calcular_porcentagem(valor, percentual):
    return valor * percentual / 100


def calcular_imc(peso, altura):
    return peso / (altura ** 2)


def classificar_imc(imc):
    if imc < 18.5:
        return "Abaixo do peso"
    elif imc < 25:
        return "Peso normal"
    elif imc < 30:
        return "Sobrepeso"
    else:
        return "Obesidade"