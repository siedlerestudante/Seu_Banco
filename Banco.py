import datetime

LIMITE = 10

class ContaBancaria:
    def __init__(self, titular, saldo):

        self.titular = titular
        self.saldo = saldo
        self.transacoes = 0
        self.historico = []
        self.transacao = {}
        self.data_atual = datetime.date.today()

    def qnt_saldo(self):
        print(f"O saldo é de {self.saldo:.2f}")

    def depositar(self):
        self.verificar_limite_diario()

        if self.transacoes< LIMITE:
            valor = float(input("Quanto gostaria de depósitar? R$ "))
            if valor > 0:
                self.saldo += valor
                self.registrar_transações("Deposito", valor)
                print("Depósito realizada com sucesso")
                print(f"O saldo agora do titular {self.titular} é de R$ {self.saldo:.2f}")
            else: print("Não foi possivel realizar a transação")
        else: print("Já foi ultrapassado o limite de 10 transações diárias")


    def sacar(self):
        self.verificar_limite_diario()
        
        if self.transacoes< LIMITE:
            valor = float(input("Quanto gostaria de sacar? R$ "))
            if valor> 0 and valor <= self.saldo:   
                self.saldo -= valor
                self.registrar_transações("Saque", valor)
                print("Saque realizado com sucesso")
                print(f"O saldo agora do titular {self.titular} é de R${self.saldo:.2f}")
            else:
                print("Não foi possivel realizar a transferência")
        else: print("Já foi ultrapassado o limite de 10 transações diárias")

    def registrar_transações(self,tipo,valor):
        transacao = {"Tipo de Transação" : tipo, "Valor": valor, 
                     "Info" : datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S") }
        self.historico.append(transacao)
        self.transacoes += 1

    def verificar_limite_diario(self):
        hoje = datetime.date.today()

        if hoje != self.data_atual:
            self.transacoes = 0
            self.data_atual = hoje

    def nome_titular(self):
        print(f"o titular é {self.titular}")

    def extrato(self):
        print("====================")

        if not self.historico:
            print("Nenhuma transação foi realizada")
            print("====================")
        for transacao in self.historico:
            print(f"Tipo de Transação: {transacao['Tipo de Transação']}")
            print(f"Valor: R${transacao['Valor']}")
            print(f"[{transacao['Info']}]")
            print("====================")



class ContaPoupanca(ContaBancaria):
    def __init__(self, titular, saldo,):
        super().__init__(titular, saldo)

    def aplicar_juros(self):
        self.saldo *= 1.01
        print(f"com a taxa de 1%, o saldo agora é de {self.saldo:.2f}")

    def mostrar_juros():
        print("O juros é de 1%")

print("Bem-Vindo ao Seu-Banco, o seu banco")

t1 = ContaPoupanca(titular = str(input("qual o nome do titular? ")),saldo = 0)
def funcoes():
    print(""" 
--------------------------
0 -> Sair e fechar o Seu-Banco
1 -> Nome do Titular
2 -> Saldo Disponivel
3 -> Depositar Dinheiro
4 -> Sacar Dinheiro
5 -> Mostrar Juros Atual 
6 -> Aplicar Juros 
7 -> Mostrar Extrato Bancario
--------------------------


""")


option = 0

while True:

    funcoes()

    try:
        option += int(input("Qual função gostaria de utilizar?  " ))
    except ValueError:
        print("Digite apenas números!")
        option = 0
        continue

    if option == 0:
            print("Fechando o Seu-Banco...")
            break

    elif option == 1:
        t1.nome_titular()
        option = 0

    elif option == 2:
        t1.qnt_saldo()
        option = 0

    elif option == 3:
        t1.depositar()
        option = 0

    elif option == 4:
        t1.sacar()
        option = 0

    elif option == 5:
        ContaPoupanca.mostrar_juros()
        option = 0

    elif option == 6: 
        t1.aplicar_juros()
        option = 0

    elif option == 7:
        t1.extrato()
        option = 0

    elif option == 0:
        print("Fechando o Seu-Banco...")
        break

    else: print("não há essa opção, digite uma opção existente")
    option = 0
