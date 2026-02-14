#2) Agora vamos adicionar métodos à nossa classe. Lembre dos diferentes decoradores que aprendemos. Você 
# deve redefinir a classe com os seguintes métodos: 
# ● Um método isConcluido() que avalia se a data_hora do evento é menor que datetime.now() (a data e hora
#  atual). Em caso positivo, atualiza o atributo de instância is_concluido para o valor True. 
# ● Um método de classe num_eventos() que retorna o valor do atributo de classe total_eventos. 
# ● Um método estático valida_evento(nome, data_hora, descricao) que recebe os atributos de um evento e 
# testa os tipos de cada variável, retornando True caso todos estejam corretos e False caso contrário. 
# Para o teste, use a função nativa do Python 
# isinstance. 
# Para testar sua classe atualizada: 
# ● Crie uma instância de Evento com valor passado e chame o método isConcluido() para a instância criada. 
# Em seguida imprima o atributo is_concluido. 
# ● Invoque o método de classe num_eventos() a partir da classe Evento (ou seja, sem criar nenhuma 
# instância).
# ● Chame o método estático valida_evento() a partir da classe Evento. Experimente passar valores corretos
# e incorretos.

from datetime import datetime

class Evento:
    total_eventos = 0  # atributo de classe para contar eventos
    
    def __init__(self, titulo: str, data_hora: datetime, descricao: str):
        self.titulo = titulo
        self.data_hora = data_hora
        self.descricao = descricao
        self.is_concluido = False  # atributo de instância inicializado como False
        
        # Incrementa o contador de eventos
        Evento.total_eventos += 1
    
    def isConcluido(self):
        if self.data_hora < datetime.now():
            self.is_concluido = True
        return self.is_concluido
    
    @classmethod
    def num_eventos(cls):
        return cls.total_eventos
    
    @staticmethod
    def valida_evento(titulo, data_hora, descricao):
        # Valida se todos os parâmetros são dos tipos corretos
        return (
            isinstance(titulo, str) and
            isinstance(data_hora, datetime) and
            isinstance(descricao, str)
        )


# Testando a classe atualizada
if __name__ == "__main__":
    print("=" * 60)
    print("TESTE DA CLASSE EVENTO COM MÉTODOS ADICIONAIS")
    print("=" * 60)
    
    # Resetando o contador para testes
    Evento.total_eventos = 0
    
    print("\n1. Criando uma instância de Evento com data passada:")
    print("-" * 50)
    
    # Criando um evento com data no passado
    evento_passado = Evento(
        titulo="Reunião Anual 2023",
        data_hora=datetime(2023, 12, 31, 14, 0),  # Data no passado
        descricao="Reunião de encerramento do ano de 2023"
    )
    
    print(f"Título: {evento_passado.titulo}")
    print(f"Data/Hora: {evento_passado.data_hora}")
    print(f"Descrição: {evento_passado.descricao}")
    print(f"Is Concluído antes de chamar o método: {evento_passado.is_concluido}")
    
    # Chamando o método isConcluido()
    resultado = evento_passado.isConcluido()
    print(f"Resultado do método isConcluido(): {resultado}")
    print(f"Is Concluído após chamar o método: {evento_passado.is_concluido}")
    
    print("\n2. Testando método de classe num_eventos():")
    print("-" * 50)
    
    # Chamando o método de classe SEM criar instância
    total = Evento.num_eventos()
    print(f"Total de eventos criados (chamando pela classe): {total}")
    
    # Criando mais um evento para demonstrar
    evento_futuro = Evento(
        titulo="Conferência Tecnologia 2024",
        data_hora=datetime(2024, 12, 1, 9, 0),  # Data no futuro
        descricao="Conferência anual de tecnologia"
    )
    
    print(f"\nCriando mais um evento...")
    print(f"Total de eventos atualizado: {Evento.num_eventos()}")
    
    print("\n3. Testando método estático valida_evento():")
    print("-" * 50)
    
    # Testando com valores CORRETOS
    print("Teste 1 - Valores corretos:")
    titulo_correto = "Workshop Python"
    data_correta = datetime(2024, 6, 15, 10, 0)
    descricao_correta = "Workshop sobre programação em Python"
    
    valido = Evento.valida_evento(titulo_correto, data_correta, descricao_correta)
    print(f"  Título: {titulo_correto} (tipo: {type(titulo_correto).__name__})")
    print(f"  Data/Hora: {data_correta} (tipo: {type(data_correta).__name__})")
    print(f"  Descrição: {descricao_correta} (tipo: {type(descricao_correta).__name__})")
    print(f"  Resultado da validação: {valido}")
    
    # Testando com valores INCORRETOS - título não é string
    print("\nTeste 2 - Título incorreto (não é string):")
    titulo_incorreto = 123  # Inteiro em vez de string
    valido = Evento.valida_evento(titulo_incorreto, data_correta, descricao_correta)
    print(f"  Título: {titulo_incorreto} (tipo: {type(titulo_incorreto).__name__})")
    print(f"  Data/Hora: {data_correta} (tipo: {type(data_correta).__name__})")
    print(f"  Descrição: {descricao_correta} (tipo: {type(descricao_correta).__name__})")
    print(f"  Resultado da validação: {valido}")
    
    # Testando com valores INCORRETOS - data_hora não é datetime
    print("\nTeste 3 - Data/Hora incorreta (não é datetime):")
    data_incorreta = "2024-06-15 10:00"  # String em vez de datetime
    valido = Evento.valida_evento(titulo_correto, data_incorreta, descricao_correta)
    print(f"  Título: {titulo_correto} (tipo: {type(titulo_correto).__name__})")
    print(f"  Data/Hora: {data_incorreta} (tipo: {type(data_incorreta).__name__})")
    print(f"  Descrição: {descricao_correta} (tipo: {type(descricao_correta).__name__})")
    print(f"  Resultado da validação: {valido}")
    
    # Testando com valores INCORRETOS - descrição não é string
    print("\nTeste 4 - Descrição incorreta (não é string):")
    descricao_incorreta = 456.78  # Float em vez de string
    valido = Evento.valida_evento(titulo_correto, data_correta, descricao_incorreta)
    print(f"  Título: {titulo_correto} (tipo: {type(titulo_correto).__name__})")
    print(f"  Data/Hora: {data_correta} (tipo: {type(data_correta).__name__})")
    print(f"  Descrição: {descricao_incorreta} (tipo: {type(descricao_incorreta).__name__})")
    print(f"  Resultado da validação: {valido}")
    
    # Testando com valores INCORRETOS - todos incorretos
    print("\nTeste 5 - Todos os valores incorretos:")
    valido = Evento.valida_evento(123, "2024-06-15", 456.78)
    print(f"  Resultado da validação: {valido}")
    
    print("\n" + "=" * 60)
    print("RESUMO DOS TESTES:")
    print("=" * 60)
    print("✓ Método isConcluido() atualiza is_concluido para True quando data_hora é passada")
    print(f"✓ Método num_eventos() retorna: {Evento.num_eventos()} eventos criados")
    print("✓ Método valida_evento() retorna True apenas quando todos os tipos estão corretos")