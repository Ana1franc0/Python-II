"""
Funções auxiliares para o jogo.
"""

import os
import time
from typing import Optional
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.columns import Columns
from rich import box
import playsound

console = Console()

def imprimir_instrucoes(caminho_arquivo: str = "instrucoes.txt") -> None:
    """
    Lê e imprime as instruções do jogo formatadas.
    
    Args:
        caminho_arquivo: Caminho para o arquivo de instruções
    
    Raises:
        FileNotFoundError: Se o arquivo não existir
    """
    try:
        with open(caminho_arquivo, 'r', encoding='utf-8') as f:
            instrucoes = f.read()
        
        console.clear()
        console.print(Panel.fit(
            instrucoes,
            title="[bold]INSTRUÇÕES DO JOGO[/bold]",
            border_style="green",
            padding=(1, 2)
        ))
        
        console.print("\n[dim]Pressione qualquer tecla para continuar...[/dim]")
        input()
        
    except FileNotFoundError:
        console.print("[bold red]Arquivo de instruções não encontrado![/bold red]")
        console.print("[yellow]Mostrando instruções básicas:[/yellow]")
        console.print("\n[bold]Controles:[/bold] WASD ou setas para mover")
        console.print("[bold]Objetivo:[/bold] Encontre a saída (S) coletando itens ($)")
        console.print("\nPressione qualquer tecla para continuar...")
        input()

def imprimir_menu(nome_jogador: Optional[str] = None, cor: str = "cyan") -> str:
    """
    Imprime o menu principal e retorna a opção selecionada.
    
    Args:
        nome_jogador: Nome do jogador para personalização
        cor: Cor principal para formatação
    
    Returns:
        Opção selecionada
    """
    console.clear()
    
    # Título
    titulo = "[bold]AVENTURA NO LABIRINTO[/bold]"
    if nome_jogador:
        titulo += f"\n[dim]Bem-vindo(a), {nome_jogador}![/dim]"
    
    console.print(Panel.fit(
        titulo,
        border_style=cor
    ))
    
    # Opções do menu
    menu_table = Table(show_header=False, box=box.ROUNDED, border_style=cor)
    menu_table.add_column("Opção", style="bold yellow", width=10)
    menu_table.add_column("Descrição", style="white")
    
    menu_table.add_row("1", "▶  Jogar")
    menu_table.add_row("2", "📖  Instruções")
    menu_table.add_row("3", "🤖  Ver Solução Automática")
    menu_table.add_row("4", "🏆  Recordes")
    menu_table.add_row("5", "⚙️   Configurações")
    menu_table.add_row("0", "🚪  Sair")
    
    console.print("\n")
    console.print(Columns([menu_table], align="center", expand=False))
    console.print("\n")
    
    return console.input(f"[bold {cor}]Escolha uma opção (0-5): [/bold {cor}]").strip()

def animacao_vitoria_recursiva(nivel: int = 0, max_nivel: int = 5) -> None:
    """
    Função recursiva que exibe animação de vitória.
    
    Args:
        nivel: Nível atual da recursão
        max_nivel: Nível máximo da recursão
    
    Note:
        Esta função demonstra recursão com efeitos visuais
    """
    if nivel > max_nivel:
        return
    
    # Caso base: nível máximo alcançado
    cores = ["red", "yellow", "green", "cyan", "magenta", "white"]
    cor = cores[nivel % len(cores)]
    
    mensagens = [
        "🎉 PARABÉNS! 🎉",
        "VOCÊ VENCEU!",
        "LABIRINTO CONCLUÍDO!",
        "MESTRE DOS LABIRINTOS!",
        "CAMPEÃO!",
        "VITÓRIA!"
    ]
    
    console.print(Panel.fit(
        f"[bold {cor}]{mensagens[nivel]}[/bold {cor}]",
        border_style=cor
    ), justify="center")
    
    time.sleep(0.5)
    console.clear()
    
    # Chamada recursiva
    animacao_vitoria_recursiva(nivel + 1, max_nivel)

def formatar_texto(texto: str, estilo: str = "normal") -> str:
    """
    Formata texto com estilos Rich.
    
    Args:
        texto: Texto a formatar
        estilo: Estilo a aplicar (normal, sucesso, erro, aviso, destaque)
    
    Returns:
        Texto formatado
    """
    estilos = {
        "normal": "",
        "sucesso": "[bold green]",
        "erro": "[bold red]",
        "aviso": "[bold yellow]",
        "destaque": "[bold cyan]",
        "titulo": "[bold magenta]"
    }
    
    estilo_code = estilos.get(estilo, "")
    if estilo_code:
        return f"{estilo_code}{texto}[/{estilo_code.split('[')[1].split(']')[0]}]"
    return texto

def tocar_som(tipo: str, habilitado: bool = True) -> None:
    """
    Toca efeitos sonoros (simulado com prints).
    
    Args:
        tipo: Tipo de som (movimento, item, vitoria, derrota)
        habilitado: Se sons estão habilitados
    """
    if not habilitado:
        return
    
    sons = {
        "movimento": "🔊",
        "item": "🪙",
        "vitoria": "🎶",
        "derrota": "💥"
    }
    
    # Em um projeto real, usaria playsound para arquivos de áudio
    if tipo in sons:
        console.print(sons[tipo], end="")

def mostrar_tela_final(pontos: int, movimentos: int, itens_coletados: int, 
                      total_itens: int, vitoria: bool, cor: str = "cyan") -> None:
    """
    Mostra tela final de vitória ou derrota.
    
    Args:
        pontos: Pontuação final
        movimentos: Total de movimentos
        itens_coletados: Itens coletados
        total_itens: Total de itens disponíveis
        vitoria: True se jogador venceu
        cor: Cor principal
    """
    console.clear()
    
    if vitoria:
        titulo = "[bold green]🎉 VITÓRIA! 🎉[/bold green]"
        mensagem = "Parabéns! Você encontrou a saída!"
    else:
        titulo = "[bold red]💀 FIM DE JOGO 💀[/bold red]"
        mensagem = "Tente novamente!"
    
    console.print(Panel.fit(
        titulo + "\n\n" + mensagem,
        border_style="green" if vitoria else "red"
    ))
    
    # Estatísticas
    stats = Table(title="[bold]ESTATÍSTICAS FINAIS[/bold]", box=box.ROUNDED)
    stats.add_column("Item", style="bold")
    stats.add_column("Valor", style=cor)
    
    stats.add_row("Pontuação Final", str(pontos))
    stats.add_row("Movimentos", str(movimentos))
    stats.add_row("Itens Coletados", f"{itens_coletados}/{total_itens}")
    
    if vitoria and itens_coletados == total_itens:
        stats.add_row("Bônus Coleta Total", "+50 pontos!")
        stats.add_row("Pontuação Final", str(pontos + 50))
    
    console.print("\n")
    console.print(stats)
    
    console.print("\n\n[dim]Pressione qualquer tecla para continuar...[/dim]")
    input()