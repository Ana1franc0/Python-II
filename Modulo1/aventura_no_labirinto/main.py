#!/usr/bin/env python3

import sys
import time
from typing import Optional
import typer
from rich.console import Console
from pynput import keyboard
from pathlib import Path

# Importa módulos do pacote
from aventura_pkg import (
    criar_labirinto,
    imprimir_labirinto,
    carregar_labirinto_arquivo,
    Jogador,
    mover_jogador,
    resolver_labirinto_recursivo,
    executar_solucao_recursiva,
    imprimir_instrucoes,
    imprimir_menu,
    animacao_vitoria_recursiva,
    mostrar_tela_final,
    contar_itens,
    encontrar_saida
)

app = typer.Typer(
    name="aventura-labirinto",
    help="Aventura no Labirinto - Jogo de exploração em terminal",
    add_completion=False
)

console = Console()

# Configurações globais
CONFIG = {
    "cor_principal": "cyan",
    "som_habilitado": True,
    "dificuldade": "medio",
    "max_movimentos": 200
}

@app.command()
def main(
    nome: str = typer.Option("Aventureiro", "--nome", "-n", help="Nome do jogador"),
    cor: str = typer.Option("cyan", "--cor", "-c", 
                          help="Cor principal (red, green, yellow, blue, magenta, cyan, white)"),
    dificuldade: str = typer.Option("medio", "--dificuldade", "-d", 
                                  help="Dificuldade (facil, medio, dificil)"),
    labirinto_file: Optional[Path] = typer.Option(None, "--labirinto", "-l", 
                                                help="Arquivo de labirinto personalizado"),
    sem_som: bool = typer.Option(False, "--sem-som", help="Desabilita efeitos sonoros"),
    max_mov: int = typer.Option(200, "--max-movimentos", "-m", 
                              help="Máximo de movimentos por nível"),
    versao: bool = typer.Option(False, "--version", help="Mostra versão do jogo")
):
    """
    Aventura no Labirinto - Explore labirintos misteriosos!
    
    Exemplos:
    
    aventura-labirinto --nome Maria --cor magenta
    
    aventura-labirinto --dificuldade dificil --max-movimentos 300
    
    aventura-labirinto --labirinto ./meu_labirinto.txt
    """
    
    if versao:
        console.print("[bold]Aventura no Labirinto v1.0.0[/bold]")
        raise typer.Exit()
    
    # Validações
    cores_validas = ["red", "green", "yellow", "blue", "magenta", "cyan", "white"]
    if cor not in cores_validas:
        console.print(f"[red]Cor inválida! Use uma destas: {', '.join(cores_validas)}[/red]")
        raise typer.Exit(1)
    
    dificuldades_validas = ["facil", "medio", "dificil"]
    if dificuldade not in dificuldades_validas:
        console.print(f"[red]Dificuldade inválida! Use: {', '.join(dificuldades_validas)}[/red]")
        raise typer.Exit(1)
    
    # Atualiza configurações
    CONFIG.update({
        "cor_principal": cor,
        "som_habilitado": not sem_som,
        "dificuldade": dificuldade,
        "max_movimentos": max_mov
    })
    
    console.print(f"[bold {cor}]Iniciando Aventura no Labirinto...[/bold {cor}]")
    time.sleep(1)
    
    # Loop principal do jogo
    executar_jogo(nome, labirinto_file)

def executar_jogo(nome_jogador: str, labirinto_file: Optional[Path] = None):
    """Loop principal do jogo."""
    
    while True:
        # Menu principal
        opcao = imprimir_menu(nome_jogador, CONFIG["cor_principal"])
        
        match opcao:
            case "1":
                jogar_partida(nome_jogador, labirinto_file)
            case "2":
                imprimir_instrucoes()
            case "3":
                mostrar_solucao_automatica(nome_jogador, labirinto_file)
            case "4":
                mostrar_recordes()
            case "5":
                configurar_jogo()
            case "0":
                console.print("[bold green]Até logo! Obrigado por jogar![/bold green]")
                sys.exit(0)
            case _:
                console.print("[red]Opção inválida! Tente novamente.[/red]")
                time.sleep(1)

def jogar_partida(nome_jogador: str, labirinto_file: Optional[Path] = None):
    """Executa uma partida do jogo."""
    
    # Carrega ou cria labirinto
    if labirinto_file and labirinto_file.exists():
        labirinto, pos_inicial = carregar_labirinto_arquivo(str(labirinto_file))
        console.print(f"[yellow]Labirinto personalizado carregado![/yellow]")
    else:
        # Cria labirinto baseado na dificuldade
        tamanhos = {
            "facil": (21, 15),
            "medio": (31, 17),
            "dificil": (41, 19)
        }
        largura, altura = tamanhos[CONFIG["dificuldade"]]
        labirinto = criar_labirinto(largura, altura, CONFIG["dificuldade"])
        
        # Encontra posição inicial
        for y, linha in enumerate(labirinto):
            for x, char in enumerate(linha):
                if char == 'P':
                    pos_inicial = (x, y)
                    break
    
    # Inicializa jogador
    jogador = Jogador(
        nome=nome_jogador,
        posicao=pos_inicial,
        pontos=100  # Pontos iniciais
    )
    
    total_itens = contar_itens(labirinto)
    saida_pos = encontrar_saida(labirinto)
    
    # Listener do teclado
    listener = keyboard.Listener(on_press=lambda key: None)
    listener.start()
    
    try:
        # Loop do jogo
        while True:
            # Verifica condições de término
            if jogador.verificar_vitoria(labirinto):
                if jogador.itens_coletados == total_itens:
                    jogador.pontos += 50  # Bônus por coletar todos os itens
                mostrar_tela_final(
                    jogador.pontos,
                    jogador.movimentos,
                    jogador.itens_coletados,
                    total_itens,
                    True,
                    CONFIG["cor_principal"]
                )
                animacao_vitoria_recursiva()
                break
            
            if jogador.movimentos >= CONFIG["max_movimentos"]:
                mostrar_tela_final(
                    jogador.pontos,
                    jogador.movimentos,
                    jogador.itens_coletados,
                    total_itens,
                    False,
                    CONFIG["cor_principal"]
                )
                break
            
            # Imprime labirinto
            imprimir_labirinto(
                labirinto,
                jogador.posicao,
                jogador.pontos,
                jogador.movimentos,
                jogador.itens_coletados,
                total_itens,
                CONFIG["cor_principal"]
            )
            
            # Aguarda entrada do usuário
            with keyboard.Events() as events:
                event = events.get(1.0)
                if event is not None and isinstance(event, keyboard.Events.Press):
                    if event.key == keyboard.Key.esc:
                        console.print("[yellow]Jogo interrompido pelo jogador.[/yellow]")
                        break
                    elif event.key == keyboard.KeyCode.from_char('r'):
                        # Reinicia nível
                        console.print("[yellow]Reiniciando nível...[/yellow]")
                        time.sleep(1)
                        return jogar_partida(nome_jogador, labirinto_file)
                    else:
                        mover_jogador(jogador, labirinto, event.key)
    
    finally:
        listener.stop()

def mostrar_solucao_automatica(nome_jogador: str, labirinto_file: Optional[Path] = None):
    """Mostra solução automática do labirinto usando recursão."""
    
    console.clear()
    console.print(Panel.fit(
        "[bold]🤖 SOLUÇÃO AUTOMÁTICA 🤖[/bold]\n"
        "Assista ao algoritmo resolver o labirinto!",
        border_style="yellow"
    ))
    
    time.sleep(2)
    
    # Carrega labirinto
    if labirinto_file and labirinto_file.exists():
        labirinto, pos_inicial = carregar_labirinto_arquivo(str(labirinto_file))
    else:
        # Labirinto simples para demonstração
        labirinto = [
            ['#', '#', '#', '#', '#', '#', '#'],
            ['#', 'P', '.', '.', '.', '.', '#'],
            ['#', '#', '#', '.', '#', '.', '#'],
            ['#', '.', '.', '.', '#', '.', '#'],
            ['#', '.', '#', '#', '#', '.', '#'],
            ['#', '.', '.', '.', '.', 'S', '#'],
            ['#', '#', '#', '#', '#', '#', '#']
        ]
        pos_inicial = (1, 1)
    
    saida_pos = encontrar_saida(labirinto)
    if not saida_pos:
        console.print("[red]Saída não encontrada no labirinto![/red]")
        time.sleep(2)
        return
    
    # Encontra solução recursiva
    console.print("[yellow]Buscando solução recursiva...[/yellow]")
    time.sleep(1)
    
    solucao = resolver_labirinto_recursivo(labirinto, pos_inicial, saida_pos)
    
    if not solucao:
        console.print("[red]Não foi encontrada solução para este labirinto![/red]")
        time.sleep(2)
        return
    
    console.print(f"[green]Solução encontrada! {len(solucao)} movimentos.[/green]")
    time.sleep(1)
    
    # Executa solução
    jogador = Jogador(nome="Robô", posicao=pos_inicial)
    
    for i, comando in enumerate(solucao, 1):
        console.clear()
        console.print(Panel.fit(
            f"[bold]Solução Automática - Passo {i}/{len(solucao)}[/bold]",
            border_style="cyan"
        ))
        
        imprimir_labirinto(
            labirinto,
            jogador.posicao,
            jogador.pontos,
            jogador.movimentos,
            jogador.itens_coletados,
            0,
            CONFIG["cor_principal"]
        )
        
        # Executa movimento
        mapeamento = {'U': (0, -1), 'D': (0, 1), 'L': (-1, 0), 'R': (1, 0)}
        dx, dy = mapeamento[comando]
        jogador.mover(dx, dy, labirinto)
        
        time.sleep(0.5)
    
    console.print("[bold green]✨ Solução executada com sucesso! ✨[/bold green]")
    time.sleep(2)

def mostrar_recordes():
    """Mostra recordes (simulado)."""
    console.clear()
    
    recordes = Table(title="[bold]🏆 RECORDES 🏆[/bold]", box=box.ROUNDED)
    recordes.add_column("Posição", style="bold yellow")
    recordes.add_column("Jogador", style="bold")
    recordes.add_column("Pontuação", style="green")
    recordes.add_column("Dificuldade", style="cyan")
    
    recordes.add_row("1º", "Mario", "1250", "Difícil")
    recordes.add_row("2º", "Luigi", "980", "Médio")
    recordes.add_row("3º", "Peach", "850", "Fácil")
    recordes.add_row("4º", "Yoshi", "720", "Médio")
    recordes.add_row("5º", "Bowser", "650", "Difícil")
    
    console.print(recordes)
    console.print("\n[dim]Pressione qualquer tecla para continuar...[/dim]")
    input()

def configurar_jogo():
    """Menu de configurações."""
    console.clear()
    
    config_table = Table(title="[bold]⚙️  CONFIGURAÇÕES ⚙️[/bold]", box=box.ROUNDED)
    config_table.add_column("Configuração", style="bold")
    config_table.add_column("Valor Atual", style="cyan")
    
    config_table.add_row("Cor Principal", CONFIG["cor_principal"])
    config_table.add_row("Som Habilitado", "Sim" if CONFIG["som_habilitado"] else "Não")
    config_table.add_row("Dificuldade", CONFIG["dificuldade"].capitalize())
    config_table.add_row("Máx. Movimentos", str(CONFIG["max_movimentos"]))
    
    console.print(config_table)
    console.print("\n[dim]Para alterar configurações, reinicie o jogo com opções.[/dim]")
    console.print("\n[dim]Exemplo: aventura-labirinto --cor magenta --dificuldade dificil[/dim]")
    console.print("\n[dim]Pressione qualquer tecla para continuar...[/dim]")
    input()

if __name__ == "__main__":
    app()