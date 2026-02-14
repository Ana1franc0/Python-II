
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
import os

console = Console()

def painel_colorido(texto: str, isArquivo: bool = False) -> None:
    try:
        if isArquivo:
            if not os.path.exists(texto):
                console.print(f"[red]Erro: Arquivo '{texto}' não encontrado![/red]")
                return
            with open(texto, 'r', encoding='utf-8') as file:
                conteudo = file.read()
        else:
            conteudo = texto
        
        # Criar painel com gradiente
        panel = Panel.fit(
            Text(conteudo, justify="center"),
            title="[bold red]P[/bold red][yellow]A[/yellow][green]I[/green][cyan]N[/cyan][blue]E[/blue][magenta]L[/magenta] [white]COLORIDO[/white]",
            subtitle="[dim]Com efeito gradiente[/dim]",
            border_style="red",
            padding=(1, 2),
            style="bold white on blue"
        )
        
        console.print("\n[yellow]Painel Colorido:[/yellow]")
        console.print(panel)
        
    except Exception as e:
        console.print(f"[red]Erro ao criar painel colorido: {e}[/red]")

def painel_com_bordas(texto: str, isArquivo: bool = False) -> None:
    try:
        if isArquivo:
            if not os.path.exists(texto):
                console.print(f"[red]Erro: Arquivo '{texto}' não encontrado![/red]")
                return
            with open(texto, 'r', encoding='utf-8') as file:
                conteudo = file.read()
        else:
            conteudo = texto
        
        # Painel com bordas ASCII
        panel_ascii = Panel(
            conteudo,
            title="[bold]Painel com Bordas ASCII[/bold]",
            border_style="bright_green",
            box=rich.box.ASCII
        )
        
        # Painel com bordas duplas
        panel_duplo = Panel(
            "[italic]Segunda linha de conteúdo[/italic]",
            title="[bold]Painel com Bordas Duplas[/bold]",
            border_style="bright_yellow",
            box=rich.box.DOUBLE
        )
        
        console.print("\n[yellow]Painéis com Bordas Personalizadas:[/yellow]")
        console.print(panel_ascii)
        console.print("\n")
        console.print(panel_duplo)
        
    except Exception as e:
        console.print(f"[red]Erro ao criar painel com bordas: {e}[/red]")