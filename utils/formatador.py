class Formatador:

    @staticmethod
    def titulo(texto):
        print("\n" + "=" * 50)
        print(texto.center(50))
        print("=" * 50)

    @staticmethod
    def sucesso(mensagem):
        print(f"\n[SUCESSO] {mensagem}")

    @staticmethod
    def erro(mensagem):
        print(f"\n[ERRO] {mensagem}")

    @staticmethod
    def aviso(mensagem):
        print(f"\n[AVISO] {mensagem}")

    @staticmethod
    def separador():
        print("-" * 50)