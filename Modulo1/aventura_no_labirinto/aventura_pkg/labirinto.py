"""
criação, carregamento e manipulação do labirinto.

"""

import random
from typing import List, Tuple, Optional
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

def criar_labirinto(largura: int = 15, altura: int = 15, dificuldade: str = "medio") -> List[List[str]]:
    """
    Cria um labirinto aleatório usando algoritmo de backtracking.
    
    Args:
        largura: Largura do labirinto (deve ser ímpar)
        altura: Altura do labirinto (deve ser ímpar)
        dificuldade: Nível de dificuldade (facil, medio, dificil)
    
    Returns:
        Matriz representando o labirinto
    
    Raises:
        ValueError: Se largura ou altura não forem ímpares
    """
    if largura % 2 == 0 or altura % 2 == 0:
        raise ValueError("Largura e altura devem ser números ímpares")
    
    # Inicializa labirinto com paredes
    labirinto = [['#' for _ in range(largura)] for _ in range(altura)]
    
    # Define parâmetros baseado na dificuldade
    if dificuldade == "facil":
        densidade_itens = 0.05
        max_recursao = 500
    elif dificuldade == "medio":
        densidade_itens = 0.07
        max_recursao = 1000
    else:  # dificil
        densidade_itens = 0.1
        max_recursao = 2000
    
    # Função recursiva interna para gerar caminhos
    def _gerar_caminhos(x: int, y: int, visitados: set, contador: int = 0) -> bool:
        """Função recursiva para gerar caminhos no labirinto."""
        if contador > max_recursao:
            return False
        
        visitados.add((x, y))
        labirinto[y][x] = '.'
        
        # Direções possíveis
        direcoes = [(0, 2), (2, 0), (0, -2), (-2, 0)]
        random.shuffle(direcoes)
        
        for dx, dy in direcoes:
            nx, ny = x + dx, y + dy
            if 0 < nx < largura-1 and 0 < ny < altura-1 and (nx, ny) not in visitados:
                # Remove parede entre células
                labirinto[y + dy//2][x + dx//2] = '.'
                if not _gerar_caminhos(nx, ny, visitados, contador + 1):
                    return False
        
        return True
    
    # Começa de uma posição ímpar
    start_x, start_y = 1, 1
    _gerar_caminhos(start_x, start_y, set())
    
    # Adiciona itens aleatoriamente
    for y in range(1, altura-1):
        for x in range(1, largura-1):
            if labirinto[y][x] == '.' and random.random() < densidade_itens:
                labirinto[y][x] = '$'
    
    # Define entrada e saída
    labirinto[1][0] = 'P'  # Entrada com jogador
    labirinto[altura-2][largura-1] = 'S'  # Saída
    
    return labirinto

def carregar_labirinto_arquivo(caminho: str) -> Tuple[List[List[str]], Tuple[int, int]]:
    """
    Carrega um labirinto de um arquivo de texto.
    
    Args:
        caminho: Caminho para o arquivo do labirinto
    
    Returns:
        Tupla contendo (labirinto, posição_inicial)
    
    Raises:
        FileNotFoundError: Se o arquivo não existir
    """
    try:
        with open(caminho, 'r') as f:
            linhas = [list(linha.rstrip('\n')) for linha in f.readlines()]
        
        # Encontra posição inicial do jogador
        pos_inicial = None
        for y, linha in enumerate(linhas):
            for x, char in enumerate(linha):
                if char == 'P':
                    pos_inicial = (x, y)
                    break
            if pos_inicial:
                break
        
        if not pos_inicial:
            pos_inicial = (1, 1)  # Posição padrão
        
        return linhas, pos_inicial
    except FileNotFoundError:
        console.print(f"[bold red]Erro: Arquivo '{caminho}' não encontrado![/bold red]")
        raise

def imprimir_labirinto(labirinto: List[List[str]], jogador_pos: Tuple[int, int], 
                      pontos: int, movimentos: int, itens_coletados: int, 
                      total_itens: int, cor: str = "cyan") -> None:
    """
    Imprime o labirinto formatado na tela usando Rich.
    
    Args:
        labirinto: Matriz do labirinto
        jogador_pos: Posição atual do jogador (x, y)
        pontos: Pontuação atual
        movimentos: Número de movimentos realizados
        itens_coletados: Itens coletados até agora
        total_itens: Total de itens no labirinto
        cor: Cor principal para formatação
    """
    console.clear()
    
    # Título
    console.print(Panel.fit(
        "[bold]AVENTURA NO LABIRINTO[/bold]",
        border_style=cor
    ))
    
    # Informações do jogo
    info_table = Table(show_header=False, box=None)
    info_table.add_column("Estatística", style="bold")
    info_table.add_column("Valor", style=f"bold {cor}")
    
    info_table.add_row("Pontuação:", f"{pontos}")
    info_table.add_row("Movimentos:", f"{movimentos}")
    info_table.add_row("Itens:", f"{itens_coletados}/{total_itens}")
    
    console.print(info_table)
    console.print()
    
    # Imprime labirinto com cores
    for y, linha in enumerate(labirinto):
        linha_str = ""
        for x, char in enumerate(linha):
            if (x, y) == jogador_pos:
                linha_str += f"[bold yellow]P[/bold yellow]"
            elif char == '#':
                linha_str += f"[{cor}]#[/{cor}]"
            elif char == '$':
                linha_str += "[bold green]$[/bold green]"
            elif char == 'S':
                linha_str += "[bold red]S[/bold red]"
            elif char == '.':
                linha_str += " "
            else:
                linha_str += char
        console.print(linha_str)
    
    console.print()
    
    # Legenda
    legenda = Table(show_header=False, box=None)
    legenda.add_column("Símbolo", style="bold")
    legenda.add_column("Significado", style="dim")
    
    legenda.add_row("[bold yellow]P[/bold yellow]", "Jogador")
    legenda.add_row(f"[{cor}]#[/{cor}]", "Parede")
    legenda.add_row("[bold green]$[/bold green]", "Item (+10 pts)")
    legenda.add_row("[bold red]S[/bold red]", "Saída")
    
    console.print(legenda)
    console.print("\n[dim]Controles: WASD/↑↓←→ para mover, ESC para sair, R para reiniciar[/dim]")

def contar_itens(labirinto: List[List[str]]) -> int:
    """
    Conta quantos itens ($) existem no labirinto.
    
    Args:
        labirinto: Matriz do labirinto
    
    Returns:
        Número total de itens
    """
    return sum(linha.count('$') for linha in labirinto)

def encontrar_saida(labirinto: List[List[str]]) -> Optional[Tuple[int, int]]:
    """
    Encontra a posição da saída no labirinto.
    
    Args:
        labirinto: Matriz do labirinto
    
    Returns:
        Posição (x, y) da saída ou None se não encontrada
    """
    for y, linha in enumerate(labirinto):
        for x, char in enumerate(linha):
            if char == 'S':
                return (x, y)
    return None