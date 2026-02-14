
import argparse
import sys
from rich.console import Console

# Importar módulos do pacote
from personalizador import layout, painel, progresso, estilo

console = Console()

# Mapeamento de módulos
MODULOS = {
    '1': 'layout',
    '2': 'painel', 
    '3': 'progresso',
    '4': 'estilo',
    'layout': 'layout',
    'painel': 'painel',
    'progresso': 'progresso',
    'estilo': 'estilo'
}

# Mapeamento de funções por módulo
FUNCOES = {
    'layout': {
        '1': 'layout_colunas',
        '2': 'layout_hierarquico',
        'layout_colunas': 'layout_colunas',
        'layout_hierarquico': 'layout_hierarquico'
    },
    'painel': {
        '1': 'painel_colorido',
        '2': 'painel_com_bordas',
        'painel_colorido': 'painel_colorido',
        'painel_com_bordas': 'painel_com_bordas'
    },
    'progresso': {
        '1': 'progresso_simples',
        '2': 'progresso_multiplo',
        'progresso_simples': 'progresso_simples',
        'progresso_multiplo': 'progresso_multiplo'
    },
    'estilo': {
        '1': 'estilo_tabela',
        '2': 'estilo_sintaxe',
        'estilo_tabela': 'estilo_tabela',
        'estilo_sintaxe': 'estilo_sintaxe'
    }
}

def listar_opcoes():
    """Lista todas as opções disponíveis."""
    console.print("\n[bold cyan]MÓDULOS DISPONÍVEIS:[/bold cyan]")
    console.print("  [yellow]ID  Nome      Descrição[/yellow]")
    console.print("  1   layout    Layouts com colunas e hierarquia")
    console.print("  2   painel    Painéis coloridos e com bordas")
    console.print("  3   progresso Barras de progresso simples e múltiplas")
    console.print("  4   estilo    Tabelas e realce de sintaxe")
    
    console.print("\n[bold cyan]FUNÇÕES DISPONÍVEIS:[/bold cyan]")
    for modulo_id, modulo_nome in MODULOS.items():
        if modulo_id.isdigit():
            modulo_obj = getattr(sys.modules[__name__], modulo_nome)
            console.print(f"\n  [yellow]Módulo: {modulo_nome}[/yellow]")
            for func_id, func_nome in FUNCOES[modulo_nome].items():
                if func_id.isdigit():
                    func_obj = getattr(modulo_obj, func_nome)
                    console.print(f"    ID: {func_id} - {func_nome}: {func_obj.__doc__.split('.')[0]}")

def executar_funcao(modulo_nome, funcao_nome, texto, is_arquivo):
    """Executa a função selecionada."""
    try:
        # Obter referência ao módulo
        if modulo_nome == 'layout':
            modulo = layout
        elif modulo_nome == 'painel':
            modulo = painel
        elif modulo_nome == 'progresso':
            modulo = progresso
        elif modulo_nome == 'estilo':
            modulo = estilo
        else:
            console.print(f"[red]Erro: Módulo '{modulo_nome}' não encontrado![/red]")
            return
        
        # Obter referência à função
        if funcao_nome in FUNCOES[modulo_nome]:
            funcao_real = FUNCOES[modulo_nome][funcao_nome]
            funcao = getattr(modulo, funcao_real)
        else:
            console.print(f"[red]Erro: Função '{funcao_nome}' não encontrada no módulo '{modulo_nome}'![/red]")
            return
        
        # Executar função
        console.print(f"\n[green]Executando:[/green] {modulo_nome}.{funcao.__name__}")
        console.print(f"[green]Texto/Arquivo:[/green] {texto}")
        console.print(f"[green]Tipo:[/green] {'Arquivo' if is_arquivo else 'Texto direto'}")
        console.print("-" * 50)
        
        funcao(texto, is_arquivo)
        
    except Exception as e:
        console.print(f"[red]Erro ao executar função: {e}[/red]")

def main():
    """Função principal."""
    parser = argparse.ArgumentParser(
        description='Personalizador Rich - Formatação de texto com Rich',
        epilog='Exemplo: python main.py "Olá Mundo" -m layout -f 1'
    )
    
    parser.add_argument(
        'texto',
        help='Texto a ser formatado ou caminho do arquivo'
    )
    
    parser.add_argument(
        '-a', '--arquivo',
        action='store_true',
        help='Indica que o argumento é um caminho de arquivo'
    )
    
    parser.add_argument(
        '-m', '--modulo',
        choices=list(MODULOS.keys()),
        default='1',
        help='Módulo a ser usado. Opções: 1=layout, 2=painel, 3=progresso, 4=estilo (ou use o nome)'
    )
    
    parser.add_argument(
        '-f', '--funcao',
        help='Função a ser usada. Use "listar" para ver todas as opções. Para módulo layout: 1=layout_colunas, 2=layout_hierarquico'
    )
    
    parser.add_argument(
        '-l', '--listar',
        action='store_true',
        help='Lista todas as opções disponíveis e sai'
    )
    
    args = parser.parse_args()
    
    # Listar opções se solicitado
    if args.listar or args.funcao == 'listar':
        listar_opcoes()
        return
    
    # Validar função
    if not args.funcao:
        console.print("[red]Erro: Você deve especificar uma função com -f[/red]")
        console.print("[yellow]Use -f listar para ver as opções[/yellow]")
        listar_opcoes()
        return
    
    # Obter nome real do módulo
    modulo_nome = MODULOS[args.modulo]
    
    # Verificar se a função existe
    if args.funcao not in FUNCOES[modulo_nome]:
        console.print(f"[red]Erro: Função '{args.funcao}' não encontrada no módulo '{modulo_nome}'![/red]")
        console.print(f"[yellow]Funções disponíveis para {modulo_nome}:[/yellow]")
        for func_id, func_nome in FUNCOES[modulo_nome].items():
            if func_id.isdigit():
                console.print(f"  {func_id}: {func_nome}")
        return
    
    # Executar função
    executar_funcao(modulo_nome, args.funcao, args.texto, args.arquivo)

if __name__ == "__main__":
    main()