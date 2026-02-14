# 1) Vamos criar aos pouquinhos uma classe Evento que registra eventos de um calendário. Pra começar, 
# nessa questão você deve: - Criar uma classe chamada Evento 
# - Adicionar um atributo de classe total_eventos que será usado para contar o número total de eventos 
# (instâncias de classe) criadas. ○ Implemente o método construtor que deve receber os parâmetros titulo 
# (string), data_hora (datetime), descrição (string). Crie e inicialize um atributo de instância para cada 
# um dos parâmetros citados.
# - O construtor também deve inicializar um atributo de instância is_concluido = False. Esse atributo será
# utilizado mais à frente. ○ No construtor você também deve incrementar o atributo de classe total_eventos
# em 1 a cada nova instância criada. 
# Teste o seu código criando duas diferentes instâncias de evento (preencha os atributos como quiser) e 
# imprimindo todos os seus atributos (de classe e de instância). 
# Consulte este tutorial biblioteca datetime caso não esteja familiarizado. 

from datetime import datetime

class Evento:
    total_eventos = 0  # atributo de classe
    
    def __init__(self, titulo: str, data_hora: datetime, descricao: str):
        self.titulo = titulo
        self.data_hora = data_hora
        self.descricao = descricao
        self.is_concluido = False
        
        # Incrementa o contador de eventos
        Evento.total_eventos += 1

# Testando a classe
if __name__ == "__main__":
    print("=== Teste 1: Criando duas instâncias ===")
    
    # Criando eventos
    evento1 = Evento(
        titulo="Reunião de Projeto",
        data_hora=datetime(2024, 10, 15, 14, 30),
        descricao="Reunião semanal do projeto"
    )
    
    evento2 = Evento(
        titulo="Aniversário",
        data_hora=datetime(2024, 12, 25, 19, 0),
        descricao="Festa de aniversário"
    )
    
    # Imprimindo atributos
    print(f"Evento 1:")
    print(f"  Título: {evento1.titulo}")
    print(f"  Data/Hora: {evento1.data_hora}")
    print(f"  Descrição: {evento1.descricao}")
    print(f"  Concluído: {evento1.is_concluido}")
    print(f"  Total de eventos: {Evento.total_eventos}")
    
    print(f"\nEvento 2:")
    print(f"  Título: {evento2.titulo}")
    print(f"  Data/Hora: {evento2.data_hora}")
    print(f"  Descrição: {evento2.descricao}")
    print(f"  Concluído: {evento2.is_concluido}")
    print(f"  Total de eventos: {Evento.total_eventos}")

from datetime import datetime

class Evento:
    total_eventos = 0  # atributo de classe
    
    def __init__(self, titulo: str, data_hora: datetime, descricao: str):
        self.titulo = titulo
        self.data_hora = data_hora
        self.descricao = descricao
        self.is_concluido = False
        
        # Incrementa o contador de eventos
        Evento.total_eventos += 1
    
    def isConcluido(self):
        """Verifica se o evento já passou e atualiza o status"""
        if self.data_hora < datetime.now():
            self.is_concluido = True
        return self.is_concluido
    
    @classmethod
    def num_eventos(cls):
        """Retorna o número total de eventos criados"""
        return cls.total_eventos
    
    @staticmethod
    def valida_evento(titulo: str, data_hora: datetime, descricao: str):
        """Valida os tipos dos atributos do evento"""
        return (
            isinstance(titulo, str) and
            isinstance(data_hora, datetime) and
            isinstance(descricao, str)
        )
    


# Testando a classe atualizada
if __name__ == "__main__":
    print("=== Teste 2: Métodos adicionais ===")
    
    # Criando um evento no passado
    evento_passado = Evento(
        titulo="Evento Passado",
        data_hora=datetime(2023, 12, 31, 23, 59),
        descricao="Um evento que já aconteceu"
    )
    
    # Testando método isConcluido()
    evento_passado.isConcluido()
    print(f"Evento passado está concluído? {evento_passado.is_concluido}")
    
    # Testando método de classe num_eventos()
    print(f"Número total de eventos: {Evento.num_eventos()}")
    
    # Testando método estático com valores corretos
    dados_corretos = Evento.valida_evento(
        titulo="Teste",
        data_hora=datetime.now(),
        descricao="Descrição teste"
    )
    print(f"Validação com dados corretos: {dados_corretos}")
    
    # Testando método estático com valores incorretos
    dados_incorretos = Evento.valida_evento(
        titulo="Teste",
        data_hora="2024-10-10",  # string em vez de datetime
        descricao="Descrição teste"
    )
    print(f"Validação com dados incorretos: {dados_incorretos}")

from datetime import datetime

class Evento:
    total_eventos = 0  # atributo de classe
    
    def __init__(self, titulo: str, data_hora: datetime, descricao: str):
        self.titulo = titulo
        self.data_hora = data_hora
        self.descricao = descricao
        self.is_concluido = False
        
        # Incrementa o contador de eventos
        Evento.total_eventos += 1
    
    def isConcluido(self):
        """Verifica se o evento já passou e atualiza o status"""
        if self.data_hora < datetime.now():
            self.is_concluido = True
        return self.is_concluido
    
    @classmethod
    def num_eventos(cls):
        """Retorna o número total de eventos criados"""
        return cls.total_eventos
    
    @staticmethod
    def valida_evento(titulo: str, data_hora: datetime, descricao: str):
        """Valida os tipos dos atributos do evento"""
        return (
            isinstance(titulo, str) and
            isinstance(data_hora, datetime) and
            isinstance(descricao, str)
        )
    
    # Métodos mágicos
    def __str__(self):
        """Retorna representação string do evento"""
        return (f"Evento: {self.titulo}, "
                f"Data: {self.data_hora.strftime('%d/%m/%Y %H:%M')}, "
                f"Descrição: {self.descricao}, "
                f"Concluido: {self.is_concluido}")
    
    # Métodos de comparação baseados em data_hora
    def __eq__(self, other):
        if not isinstance(other, Evento):
            return NotImplemented
        return self.data_hora == other.data_hora
    
    def __ne__(self, other):
        if not isinstance(other, Evento):
            return NotImplemented
        return self.data_hora != other.data_hora
    
    def __lt__(self, other):
        if not isinstance(other, Evento):
            return NotImplemented
        return self.data_hora < other.data_hora
    
    def __le__(self, other):
        if not isinstance(other, Evento):
            return NotImplemented
        return self.data_hora <= other.data_hora
    
    def __gt__(self, other):
        if not isinstance(other, Evento):
            return NotImplemented
        return self.data_hora > other.data_hora
    
    def __ge__(self, other):
        if not isinstance(other, Evento):
            return NotImplemented
        return self.data_hora >= other.data_hora




# Testando métodos mágicos
if __name__ == "__main__":
    print("=== Teste 3: Métodos mágicos ===")
    
    # Resetando contador para teste
    Evento.total_eventos = 0
    
    # Criando dois eventos com datas diferentes
    evento_antigo = Evento(
        titulo="Evento Antigo",
        data_hora=datetime(2024, 5, 1, 10, 0),
        descricao="Evento mais antigo"
    )
    
    evento_recente = Evento(
        titulo="Evento Recente",
        data_hora=datetime(2024, 6, 1, 10, 0),
        descricao="Evento mais recente"
    )
    
    # Testando __str__
    print("Impressão dos eventos usando print():")
    print(f"Evento 1: {evento_antigo}")
    print(f"Evento 2: {evento_recente}")
    
    # Testando comparações
    print("\nComparações entre eventos:")
    print(f"evento_antigo == evento_recente: {evento_antigo == evento_recente}")
    print(f"evento_antigo != evento_recente: {evento_antigo != evento_recente}")
    print(f"evento_antigo < evento_recente: {evento_antigo < evento_recente}")
    print(f"evento_antigo <= evento_recente: {evento_antigo <= evento_recente}")
    print(f"evento_antigo > evento_recente: {evento_antigo > evento_recente}")
    print(f"evento_antigo >= evento_recente: {evento_antigo >= evento_recente}")
    
    # Criando um terceiro evento com mesma data do primeiro
    evento_igual = Evento(
        titulo="Evento Igual",
        data_hora=datetime(2024, 5, 1, 10, 0),
        descricao="Evento com mesma data do primeiro"
    )
    
    print(f"\nComparação com evento de mesma data:")
    print(f"evento_antigo == evento_igual: {evento_antigo == evento_igual}")
    print(f"evento_antigo != evento_igual: {evento_antigo != evento_igual}")





from datetime import datetime

class Evento:
    total_eventos = 0  # atributo de classe
    
    def __init__(self, titulo: str, data_hora: datetime, descricao: str):
        self.titulo = titulo
        self.data_hora = data_hora
        self.descricao = descricao
        self.is_concluido = False
        
        # Incrementa o contador de eventos
        Evento.total_eventos += 1
    
    def isConcluido(self):
        """Verifica se o evento já passou e atualiza o status"""
        if self.data_hora < datetime.now():
            self.is_concluido = True
        return self.is_concluido
    
    @classmethod
    def num_eventos(cls):
        """Retorna o número total de eventos criados"""
        return cls.total_eventos
    
    @staticmethod
    def valida_evento(titulo: str, data_hora: datetime, descricao: str):
        """Valida os tipos dos atributos do evento"""
        return (
            isinstance(titulo, str) and
            isinstance(data_hora, datetime) and
            isinstance(descricao, str)
        )
    
    # Métodos mágicos
    def __str__(self):
        """Retorna representação string do evento"""
        return (f"Evento: {self.titulo}, "
                f"Data: {self.data_hora.strftime('%d/%m/%Y %H:%M')}, "
                f"Descrição: {self.descricao}, "
                f"Concluido: {self.is_concluido}")
    
    # Métodos de comparação baseados em data_hora
    def __eq__(self, other):
        if not isinstance(other, Evento):
            return NotImplemented
        return self.data_hora == other.data_hora
    
    def __ne__(self, other):
        if not isinstance(other, Evento):
            return NotImplemented
        return self.data_hora != other.data_hora
    
    def __lt__(self, other):
        if not isinstance(other, Evento):
            return NotImplemented
        return self.data_hora < other.data_hora
    
    def __le__(self, other):
        if not isinstance(other, Evento):
            return NotImplemented
        return self.data_hora <= other.data_hora
    
    def __gt__(self, other):
        if not isinstance(other, Evento):
            return NotImplemented
        return self.data_hora > other.data_hora
    
    def __ge__(self, other):
        if not isinstance(other, Evento):
            return NotImplemented
        return self.data_hora >= other.data_hora


# Teste completo
if __name__ == "__main__":
    print("=" * 50)
    print("TESTE COMPLETO DA CLASSE EVENTO")
    print("=" * 50)
    
    # Resetando contador para testes limpos
    Evento.total_eventos = 0
    
    print("\n1. Criando dois eventos:")
    evento1 = Evento(
        "Reunião de Equipe",
        datetime(2024, 11, 20, 9, 0),
        "Reunião diária da equipe"
    )
    
    evento2 = Evento(
        "Almoço com Cliente",
        datetime(2024, 11, 22, 12, 30),
        "Almoço de negócios"
    )
    
    print(f"Evento 1: {evento1}")
    print(f"Evento 2: {evento2}")
    
    print(f"\n2. Total de eventos criados: {Evento.num_eventos()}")
    
    print("\n3. Testando método isConcluido():")
    evento_passado = Evento(
        "Evento Passado",
        datetime(2023, 1, 1, 0, 0),
        "Evento que já aconteceu"
    )
    evento_passado.isConcluido()
    print(f"Evento passado está concluído? {evento_passado.is_concluido}")
    
    print("\n4. Testando validação estática:")
    print(f"Validação correta: {Evento.valida_evento('Teste', datetime.now(), 'Desc')}")
    print(f"Validação incorreta: {Evento.valida_evento('Teste', '2024-01-01', 'Desc')}")
    
    print("\n5. Testando comparações:")
    print(f"evento1 < evento2: {evento1 < evento2}")
    print(f"evento1 > evento2: {evento1 > evento2}")
    print(f"evento1 == evento2: {evento1 == evento2}")
    print(f"evento1 != evento2: {evento1 != evento2}")