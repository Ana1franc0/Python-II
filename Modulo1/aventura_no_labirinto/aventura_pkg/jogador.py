"""
Movimentação e controle do jogador.
"""

from typing import List, Tuple, Optional, Deque
from collections import deque
from dataclasses import dataclass
from pynput import keyboard
import time

@dataclass
class Jogador:
    """Classe que representa o jogador no labirinto."""
    nome: str
    posicao: Tuple[int, int]
    pontos: int = 0
    movimentos: int = 0
    itens_coletados: int = 0
    historico: Deque[Tuple[int, int]] = None
    
    def __post_init__(self):
        if self.historico is None:
            self.historico = deque(maxlen=100)
        self.historico.append(self.posicao)
    
    def mover(self, dx: int, dy: int, labirinto: List[List[str]]) -> bool:
        """
        Move o jogador se a posição é válida.
        
        Args:
            dx: Deslocamento em x
            dy: Deslocamento em y
            labirinto: Matriz do labirinto
        
        Returns:
            True se movimento foi válido, False caso contrário
        """
        x, y = self.posicao
        novo_x, novo_y = x + dx, y + dy
        
        # Verifica limites
        if (novo_y < 0 or novo_y >= len(labirinto) or 
            novo_x < 0 or novo_x >= len(labirinto[0])):
            return False
        
        # Verifica se é parede
        if labirinto[novo_y][novo_x] == '#':
            return False
        
        # Atualiza posição
        self.posicao = (novo_x, novo_y)
        self.movimentos += 1
        self.pontos -= 1  # Custo por movimento
        self.historico.append(self.posicao)
        
        # Verifica se coletou item
        if labirinto[novo_y][novo_x] == '$':
            self.itens_coletados += 1
            self.pontos += 10
            labirinto[novo_y][novo_x] = '.'  # Remove item
        
        return True
    
    def verificar_vitoria(self, labirinto: List[List[str]]) -> bool:
        """
        Verifica se o jogador chegou na saída.
        
        Args:
            labirinto: Matriz do labirinto
        
        Returns:
            True se jogador está na saída, False caso contrário
        """
        x, y = self.posicao
        return labirinto[y][x] == 'S'

def mover_jogador(jogador: Jogador, labirinto: List[List[str]], 
                  tecla: keyboard.KeyCode) -> Optional[Tuple[int, int]]:
    """
    Processa tecla pressionada e move jogador correspondente.
    
    Args:
        jogador: Instância do jogador
        labirinto: Matriz do labirinto
        tecla: Tecla pressionada
    
    Returns:
        Deslocamento (dx, dy) ou None se tecla inválida
    """
    mapeamento = {
        'w': (0, -1), 'W': (0, -1), keyboard.Key.up: (0, -1),
        's': (0, 1), 'S': (0, 1), keyboard.Key.down: (0, 1),
        'a': (-1, 0), 'A': (-1, 0), keyboard.Key.left: (-1, 0),
        'd': (1, 0), 'D': (1, 0), keyboard.Key.right: (1, 0),
    }
    
    if tecla in mapeamento:
        dx, dy = mapeamento[tecla]
        if jogador.mover(dx, dy, labirinto):
            return (dx, dy)
    
    return None

def resolver_labirinto_recursivo(labirinto: List[List[str]], 
                                inicio: Tuple[int, int], 
                                saida: Tuple[int, int]) -> Optional[List[str]]:
    """
    Função recursiva que encontra solução para o labirinto.
    
    Args:
        labirinto: Matriz do labirinto
        inicio: Posição inicial (x, y)
        saida: Posição da saída (x, y)
    
    Returns:
        Lista de comandos ('U', 'D', 'L', 'R') ou None se não há solução
    """
    visitados = set()
    direcoes = [('U', 0, -1), ('D', 0, 1), ('L', -1, 0), ('R', 1, 0)]
    
    def _buscar(pos: Tuple[int, int], caminho: List[str]) -> Optional[List[str]]:
        """Função recursiva interna de busca."""
        x, y = pos
        
        # Caso base: chegou na saída
        if (x, y) == saida:
            return caminho.copy()
        
        # Caso base: posição inválida ou já visitada
        if (y < 0 or y >= len(labirinto) or 
            x < 0 or x >= len(labirinto[0]) or 
            labirinto[y][x] == '#' or 
            (x, y) in visitados):
            return None
        
        visitados.add((x, y))
        
        # Tenta todas as direções
        for direcao, dx, dy in direcoes:
            novo_caminho = caminho + [direcao]
            resultado = _buscar((x + dx, y + dy), novo_caminho)
            if resultado:
                return resultado
        
        # Backtracking
        visitados.remove((x, y))
        return None
    
    return _buscar(inicio, [])

def executar_solucao_recursiva(labirinto: List[List[str]], 
                               jogador: Jogador,
                               comandos: List[str],
                               delay: float = 0.3) -> None:
    """
    Executa automaticamente a solução encontrada recursivamente.
    
    Args:
        labirinto: Matriz do labirinto
        jogador: Instância do jogador
        comandos: Lista de comandos a executar
        delay: Atraso entre movimentos (segundos)
    """
    mapeamento = {
        'U': (0, -1),
        'D': (0, 1),
        'L': (-1, 0),
        'R': (1, 0)
    }
    
    for comando in comandos:
        dx, dy = mapeamento[comando]
        jogador.mover(dx, dy, labirinto)
        time.sleep(delay)