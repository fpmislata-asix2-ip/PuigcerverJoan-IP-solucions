class CompteBancari:
    """Classe que representa un compte bancari"""

    def __init__(self, iban, titular, saldo):
        self.iban = iban
        self.titular = titular
        self.__saldo = saldo

    def __repr__(self):
        return f"CompteBancari(iban={self.iban},titular={self.titular},saldo={self.__saldo})"

    def ingresar(self, quantitat):
        if quantitat > 0:
            self.__saldo += quantitat

    def retirar(self, quantitat):
        if quantitat > 0 and self.__saldo >= quantitat:
            self.__saldo -= quantitat


if __name__ == "__main__":
    compte = CompteBancari("ES80 AAAA", "Joan", 100)
    print(compte)

    print()
    print("INGRES 50€")
    compte.ingresar(50)
    print(compte)

    print()
    print("RETIRAR 100€")
    compte.retirar(100)
    print(compte)