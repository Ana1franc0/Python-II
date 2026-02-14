
from rich.console import Console
from rich.text import Text
from rich.syntax import Syntax
from rich.table import Table
import os

console = Console()

def estilo_tabela(texto: str, isArquivo: bool = False) -> None:
    try:
        if isArquivo:
            if not os.path.exists(texto):
                console.print(f"[red]Erro: Arquivo '{texto}' não encontrado![/red]")
                return
            with open(texto, 'r', encoding='utf-8') as file:
                conteudo = file.read()
        else:
            conteudo = texto
        
        # Criar tabela para exibir o conteúdo
        table = Table(title="[bold magenta]Conteúdo Formatado em Tabela[/bold magenta]")
        
        table.add_column("Linha", justify="right", style="cyan", no_wrap=True)
        table.add_column("Conteúdo", style="magenta")
        table.add_column("Tamanho", justify="right", style="green")
        
        # Adicionar cada linha como uma linha da tabela
        linhas = conteudo.split('\n')
        for i, linha in enumerate(linhas[:10], 1):  # Limitar a 10 linhas
            table.add_row(str(i), linha, str(len(linha)))
        
        if len(linhas) > 10:
            table.add_row("...", f"[dim]{len(linhas) - 10} linhas ocultas[/dim]", "...")
        
        console.print("\n[yellow]Estilo Tabela:[/yellow]")
        console.print(table)
        
    except Exception as e:
        console.print(f"[red]Erro ao criar tabela: {e}[/red]")

def estilo_sintaxe(texto: str, isArquivo: bool = False) -> None:
    try:
        if isArquivo:
            if not os.path.exists(texto):
                console.print(f"[red]Erro: Arquivo '{texto}' não encontrado![/red]")
                return
            with open(texto, 'r', encoding='utf-8') as file:
                conteudo = file.read()
            extensao = os.path.splitext(texto)[1][1:] or "txt"
        else:
            conteudo = texto
            extensao = "txt"
        
        # Aplicar realce de sintaxe
        syntax = Syntax(
            conteudo,
            extensao,
            theme="monokai",
            line_numbers=True,
            word_wrap=True
        )
        
        console.print("\n[yellow]Estilo com Realce de Sintaxe:[/yellow]")
        console.print(syntax)
        
    except Exception as e:
        console.print(f"[red]Erro ao aplicar realce de sintaxe: {e}[/red]")