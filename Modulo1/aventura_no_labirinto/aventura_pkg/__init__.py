
from .labirinto import criar_labirinto, imprimir_labirinto, carregar_labirinto_arquivo
from .jogador import Jogador, mover_jogador, resolver_labirinto_recursivo
from .utils import (
    imprimir_instrucoes, 
    imprimir_menu, 
    animacao_vitoria_recursiva,
    formatar_texto
)

__version__ = "1.0.0"
__author__ = "Aluno Python Intermediário"
__all__ = [
    "criar_labirinto",
    "imprimir_labirinto",
    "carregar_labirinto_arquivo",
    "Jogador",
    "mover_jogador",
    "resolver_labirinto_recursivo",
    "imprimir_instrucoes",
    "imprimir_menu",
    "animacao_vitoria_recursiva",
    "formatar_texto"
]