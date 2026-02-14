#3) Vamos incluir métodos mágicos! ✨
# Redefina a classe incluindo: 
# - Método __str__ que imprime os atributos do evento na forma "Evento: titulo, Data: data_hora, 
# Descrição: descricao, Concluido: is_concluido". 
# - Implemente os métodos de comparação __eq__, __ne__, __lt__, __le__, __gt__ e __ge__ para comparar 
# eventos baseados no atributo data_hora. Esses métodos devem comparar duas instâncias de Evento e 
# retornar os resultados apropriados (True ou False). 
# Para testar, crie duas instâncias de Evento com datas diferentes. Imprima as instâncias com a função 
# print() e apresente o resultado das comparações entre eventos (==, !=, <, <=, >, >=).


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
    
    # MÉTODOS MÁGICOS 
    
    def __str__(self):
        return (f"Evento: {self.titulo}, "
                f"Data: {self.data_hora}, "
                f"Descrição: {self.descricao}, "
                f"Concluido: {self.is_concluido}")
    
    def __repr__(self):
        return f"Evento('{self.titulo}', {self.data_hora}, '{self.descricao}')"
    
    # ====================================================
    # MÉTODOS DE COMPARAÇÃO (baseados em data_hora)
    # ====================================================
    
    def __eq__(self, other):
        if not isinstance(other, Evento):
            return NotImplemented  # Permite que Python tente a operação reversa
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


# Testando a classe com métodos mágicos
if __name__ == "__main__":
    print("=" * 60)
    print("TESTE DA CLASSE EVENTO COM MÉTODOS MÁGICOS")
    print("=" * 60)
    
    # Resetando o contador para testes limpos
    Evento.total_eventos = 0
    
    print("\n1. Criando duas instâncias de Evento com datas diferentes:")
    print("-" * 60)
    
    # Criando evento mais antigo
    evento_antigo = Evento(
        titulo="Workshop Python",
        data_hora=datetime(2024, 5, 15, 10, 0),  # 15 de maio de 2024
        descricao="Workshop introdutório de Python"
    )
    
    # Criando evento mais recente
    evento_recente = Evento(
        titulo="Conferência IA",
        data_hora=datetime(2024, 6, 20, 14, 30),  # 20 de junho de 2024
        descricao="Conferência sobre Inteligência Artificial"
    )
    
    print("✓ Eventos criados com sucesso!")
    print(f"Total de eventos: {Evento.num_eventos()}")
    
    print("\n2. Testando o método mágico __str__ com print():")
    print("-" * 60)
    
    print("Usando print(evento_antigo):")
    print(f"  {evento_antigo}")
    
    print("\nUsando print(evento_recente):")
    print(f"  {evento_recente}")
    
    print("\nUsando str() explicitamente:")
    print(f"  str(evento_antigo): {str(evento_antigo)}")
    print(f"  str(evento_recente): {str(evento_recente)}")
    
    print("\n3. Testando todos os métodos de comparação:")
    print("-" * 60)
    
    print(f"evento_antigo == evento_recente: {evento_antigo == evento_recente}")
    print(f"evento_antigo != evento_recente: {evento_antigo != evento_recente}")
    print(f"evento_antigo < evento_recente:  {evento_antigo < evento_recente}")
    print(f"evento_antigo <= evento_recente: {evento_antigo <= evento_recente}")
    print(f"evento_antigo > evento_recente:  {evento_antigo > evento_recente}")
    print(f"evento_antigo >= evento_recente: {evento_antigo >= evento_recente}")
    
    print("\n4. Testando comparações especiais:")
    print("-" * 60)
    
    # Criando um terceiro evento com mesma data do primeiro
    evento_igual_data = Evento(
        titulo="Outro Workshop Python",
        data_hora=datetime(2024, 5, 15, 10, 0),  # Mesma data do evento_antigo
        descricao="Workshop diferente mas na mesma data"
    )
    
    print("Criando evento com mesma data do evento_antigo...")
    print(f"evento_antigo == evento_igual_data (datas iguais): {evento_antigo == evento_igual_data}")
    print(f"evento_antigo != evento_igual_data: {evento_antigo != evento_igual_data}")
    print(f"evento_antigo <= evento_igual_data: {evento_antigo <= evento_igual_data}")
    print(f"evento_antigo >= evento_igual_data: {evento_antigo >= evento_igual_data}")
    
    print("\n5. Testando ordenação com listas:")
    print("-" * 60)
    
    # Criando uma lista de eventos
    eventos = [
        Evento("Evento C", datetime(2024, 12, 1, 9, 0), "Último evento"),
        Evento("Evento A", datetime(2024, 1, 1, 9, 0), "Primeiro evento"),
        Evento("Evento B", datetime(2024, 6, 1, 9, 0), "Evento do meio"),
        evento_antigo,  # 15/05/2024
        evento_recente  # 20/06/2024
    ]
    
    print("Lista de eventos antes da ordenação:")
    for i, evento in enumerate(eventos, 1):
        print(f"  {i}. {evento.titulo} - {evento.data_hora}")
    
    # Ordenando usando os métodos mágicos de comparação
    eventos_ordenados = sorted(eventos)
    
    print("\nLista de eventos após ordenação (por data):")
    for i, evento in enumerate(eventos_ordenados, 1):
        print(f"  {i}. {evento.titulo} - {evento.data_hora}")
    
    print("\n6. Testando o método __repr__:")
    print("-" * 60)
    
    print("Representação oficial (__repr__):")
    print(f"  repr(evento_antigo): {repr(evento_antigo)}")
    print(f"  repr(evento_recente): {repr(evento_recente)}")
    
    print("\n7. Testando comparação com tipos diferentes:")
    print("-" * 60)
    
    # Testando o comportamento com tipos não-Evento
    data_comparacao = datetime(2024, 6, 1, 0, 0)
    print(f"Tentando comparar evento com datetime: evento_antigo < {data_comparacao}")
    print("Resultado: ", end="")
    try:
        resultado = evento_antigo < data_comparacao
        print(resultado)
    except TypeError as e:
        print(f"Erro: {e}")
        print("(Esperado! Métodos retornam NotImplemented para tipos diferentes)")
    
    print("\n" + "=" * 60)
    print("RESUMO DOS TESTES:")
    print("=" * 60)
    print("✓ __str__ funciona com print() e str()")
    print("✓ __eq__, __ne__, __lt__, __le__, __gt__, __ge__ funcionam corretamente")
    print("✓ Eventos podem ser comparados usando operadores normais: ==, !=, <, <=, >, >=")
    print("✓ Eventos podem ser ordenados com sorted() graças aos métodos de comparação")
    print("✓ Comparações com tipos diferentes retornam NotImplemented")