
from rich.console import Console
from rich.layout import Layout
from rich.panel import Panel
from rich.text import Text
import os

console = Console()

def layout_colunas(texto: str, isArquivo: bool = False) -> None:
    try:
        if isArquivo:
            if not os.path.exists(texto):
                console.print(f"[red]Erro: Arquivo '{texto}' não encontrado![/red]")
                return
            with open(texto, 'r', encoding='utf-8') as file:
                conteudo = file.read()
        else:
            conteudo = texto
        
        # Criar layout com duas colunas
        layout = Layout()
        
        # Dividir o conteúdo em duas partes
        linhas = conteudo.split('\n')
        metade = len(linhas) // 2
        
        coluna1 = '\n'.join(linhas[:metade])
        coluna2 = '\n'.join(linhas[metade:])
        
        layout.split(
            Layout(name="esquerda"),
            Layout(name="direita")
        )
        
        layout["esquerda"].update(
            Panel(coluna1, title="Coluna 1", border_style="blue")
        )
        layout["direita"].update(
            Panel(coluna2, title="Coluna 2", border_style="green")
        )
        
        console.print("\n[yellow]Layout de Colunas:[/yellow]")
        console.print(layout)
        
    except Exception as e:
        console.print(f"[red]Erro ao processar layout: {e}[/red]")

def layout_hierarquico(texto: str, isArquivo: bool = False) -> None:
    try:
        if isArquivo:
            if not os.path.exists(texto):
                console.print(f"[red]Erro: Arquivo '{texto}' não encontrado![/red]")
                return
            with open(texto, 'r', encoding='utf-8') as file:
                conteudo = file.read()
        else:
            conteudo = texto
        
        # Criar layout hierárquico
        layout = Layout(name="root")
        
        # Dividir em cabeçalho, conteúdo e rodapé
        layout.split_column(
            Layout(name="cabecalho", size=3),
            Layout(name="principal"),
            Layout(name="rodape", size=3)
        )
        
        layout["cabecalho"].update(
            Panel.fit(
                "[bold cyan]CABEÇALHO[/bold cyan]",
                border_style="yellow"
            )
        )
        
        layout["principal"].split_row(
            Layout(
                Panel(conteudo, title="Conteúdo", border_style="magenta"),
                name="conteudo"
            ),
            Layout(
                Panel("[italic]Barra Lateral[/italic]", border_style="cyan"),
                name="sidebar"
            )
        )
        
        layout["rodape"].update(
            Panel.fit(
                "[dim]Rodapé - Fim do Conteúdo[/dim]",
                border_style="green"
            )
        )
        
        console.print("\n[yellow]Layout Hierárquico:[/yellow]")
        console.print(layout)
        
    except Exception as e:
        console.print(f"[red]Erro ao processar layout hierárquico: {e}[/red]")