class Transacao:
    def registrar(self, conta):
        pass


class Deposito(Transacao):
    def __init__(self, valor: float):
        self._valor = valor

    def registrar(self, conta):
        if conta.depositar(self._valor):
            conta._historico.adicionar(self)


class Saque(Transacao):
    def __init__(self, valor: float):
        self._valor = valor

    def registrar(self, conta):
        if conta.sacar(self._valor):
            conta._historico.adicionar(self)


class Historico:
    def __init__(self):
        self._transacoes = []

    def adicionar(self, transacao):
        self._transacoes.append(transacao)

    def listar(self):
        return self._transacoes


class Cliente:
    def __init__(self, endereco: str):
        self._endereco = endereco
        self._contas = []

    def realizar_transacao(self, conta, transacao: Transacao):
        transacao.registrar(conta)

    def adicionar_conta(self, conta):
        self._contas.append(conta)


class PessoaFisica(Cliente):
    def __init__(self, nome, cpf, data_nascimento, endereco):
        super().__init__(endereco)
        self._nome = nome
        self._cpf = cpf
        self._data_nascimento = data_nascimento


class Conta:
    def __init__(self, numero_agencia: str, numero_conta: int, cliente, historico, saldo=0):
        self._saldo = saldo
        self._numero_agencia = numero_agencia
        self._numero_conta = numero_conta
        self._cliente = cliente
        self._historico = historico

    def depositar(self, valor: float) -> bool:
        if valor <= 0:
            return False
        self._saldo += valor
        return True

    def sacar(self, valor: float) -> bool:
        if valor <= 0:
            return False
        if valor > self._saldo:
            return False

        self._saldo -= valor
        return True

    @property
    def saldo(self):
        return self._saldo

    def adicionar_transacao(self, transacao):
        self._historico.adicionar(transacao)

    @classmethod
    def nova_conta(cls, cliente, numero: int, agencia: str):
        return cls(
            agencia,
            numero,
            cliente,
            Historico(),
            0
        )


class ContaCorrente(Conta):
    def __init__(
        self,
        numero_agencia,
        numero_conta,
        cliente,
        historico,
        saldo=0,
        limite=500,
        limite_saques=3
    ):
        super().__init__(numero_agencia, numero_conta, cliente, historico, saldo)

        self._limite = limite
        self._limite_saques = limite_saques
        self._saques_realizados = 0

    def sacar(self, valor: float) -> bool:
        if valor <= 0:
            return False

        excedeu_saques = self._saques_realizados >= self._limite_saques
        excedeu_limite = valor > (self._saldo + self._limite)

        if excedeu_saques or excedeu_limite:
            return False

        self._saldo -= valor
        self._saques_realizados += 1
        return True

    
    

