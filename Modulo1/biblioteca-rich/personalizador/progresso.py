
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn
from rich.text import Text
import os
import time

console = Console()

def progresso_simples(texto: str, isArquivo: bool = False) -> None:
    try:
        if isArquivo:
            if not os.path.exists(texto):
                console.print(f"[red]Erro: Arquivo '{texto}' não encontrado![/red]")
                return
            with open(texto, 'r', encoding='utf-8') as file:
                conteudo = file.read()
        else:
            conteudo = texto
        
        # Simular processamento com barra de progresso
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
            console=console,
            transient=False
        ) as progress:
            task1 = progress.add_task("[cyan]Processando texto...", total=100)
            
            for i in range(100):
                time.sleep(0.02)  # Simular trabalho
                progress.update(task1, advance=1)
            
            console.print(f"\n[green]✓ Texto processado com sucesso![/green]")
            console.print(f"\n[bold]Conteúdo:[/bold]\n{conteudo}")
            
    except Exception as e:
        console.print(f"[red]Erro ao exibir progresso: {e}[/red]")

def progresso_multiplo(texto: str, isArquivo: bool = False) -> None:
    try:
        if isArquivo:
            if not os.path.exists(texto):
                console.print(f"[red]Erro: Arquivo '{texto}' não encontrado![/red]")
                return
            with open(texto, 'r', encoding='utf-8') as file:
                conteudo = file.read()
        else:
            conteudo = texto
        
        # Simular múltiplas tarefas
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
            console=console,
            transient=False
        ) as progress:
            # Criar múltiplas tarefas
            tarefas = [
                progress.add_task("[red]Lendo conteúdo...", total=100),
                progress.add_task("[yellow]Formatando texto...", total=100),
                progress.add_task("[green]Gerando saída...", total=100)
            ]
            
            # Simular progresso das tarefas
            for i in range(100):
                for task_id in tarefas:
                    progress.update(task_id, advance=1)
                time.sleep(0.01)
            
            console.print(f"\n[bold bright_green]✓ Todas as tarefas concluídas![/bold bright_green]")
            
            # Exibir resultado formatado
            linhas = len(conteudo.split('\n'))
            palavras = len(conteudo.split())
            
            console.print(f"\n[bold]Resumo do conteúdo:[/bold]")
            console.print(f"[cyan]Linhas:[/cyan] {linhas}")
            console.print(f"[cyan]Palavras:[/cyan] {palavras}")
            console.print(f"[cyan]Caracteres:[/cyan] {len(conteudo)}")
            
    except Exception as e:
        console.print(f"[red]Erro ao exibir progresso múltiplo: {e}[/red]")