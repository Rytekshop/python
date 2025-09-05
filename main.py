from services import EstoqueService
from models import Produto
from utils import formatar_moeda

def imprimir_produtos(service: EstoqueService):
    produtos = service.listar_produtos()
    if not produtos:
        print("\n(sem produtos cadastrados)")
        return
    print("\n" + "-" * 90)
    print(f"{'CÓDIGO':<10} {'NOME':<25} {'CATEGORIA':<15} {'QTD':>6} {'PREÇO':>12}  FORNECEDOR")
    print("-" * 90)
    for p in produtos:
        print(f"{p.codigo:<10} {p.nome:<25} {p.categoria:<15} {p.quantidade_estoque:>6} {formatar_moeda(p.preco):>12}  {p.fornecedor}")
    print("-" * 90)

def imprimir_alertas(service: EstoqueService):
    baixos = service.produtos_com_estoque_baixo()
    if baixos:
        print("\n⚠️  ALERTA: Produtos com estoque baixo:")
        for p in baixos:
            print(f" - {p.nome} (cód. {p.codigo}): {p.quantidade_estoque} unidades")
    else:
        print("\n✅ Nenhum alerta de estoque baixo.")

def ler_inteiro(mensagem: str) -> int:
    while True:
        try:
            return int(input(mensagem).strip())
        except ValueError:
            print("❌ Valor inválido, tente novamente.")

def ler_float(mensagem: str) -> float:
    while True:
        try:
            return float(input(mensagem).replace(",", ".").strip())
        except ValueError:
            print("❌ Valor inválido, tente novamente.")

def cadastrar_produto(service: EstoqueService):
    print("\n=== Cadastro de Produto ===")
    nome = input("Nome: ").strip()
    codigo = input("Código (único): ").strip().upper()  # UPPER
    categoria = input("Categoria: ").strip()
    quantidade = ler_inteiro("Quantidade inicial: ")
    preco = ler_float("Preço: ")
    descricao = input("Descrição: ").strip()
    fornecedor = input("Fornecedor: ").strip()

    try:
        produto = Produto(
            nome=nome,
            codigo=codigo,
            categoria=categoria,
            quantidade_estoque=quantidade,
            preco=preco,
            descricao=descricao,
            fornecedor=fornecedor
        )
        service.adicionar_produto(produto)
        print("✅ Produto cadastrado com sucesso!")
        imprimir_alertas(service)
    except Exception as e:
        print(f"❌ Erro ao cadastrar produto: {e}")

def remover_produto(service: EstoqueService):
    codigo = input("\nInforme o código do produto a remover: ").strip().upper()  # UPPER
    try:
        service.remover_produto(codigo)
        print("🗑️  Produto removido.")
        imprimir_alertas(service)
    except Exception as e:
        print(f"❌ {e}")

def movimentar_entrada(service: EstoqueService):
    codigo = input("\nCódigo do produto: ").strip().upper()  # UPPER
    quantidade = ler_inteiro("Quantidade a ENTRAR: ")
    try:
        service.entrada(codigo, quantidade)
        print("➕ Entrada registrada.")
        imprimir_alertas(service)
    except Exception as e:
        print(f"❌ {e}")

def movimentar_saida(service: EstoqueService):
    codigo = input("\nCódigo do produto: ").strip().upper()  # UPPER
    quantidade = ler_inteiro("Quantidade a SAIR: ")
    try:
        service.saida(codigo, quantidade)
        print("➖ Saída registrada.")
        imprimir_alertas(service)
    except Exception as e:
        print(f"❌ {e}")

def ajustar_quantidade(service: EstoqueService):
    codigo = input("\nCódigo do produto: ").strip().upper()  # UPPER
    nova_qtd = ler_inteiro("Nova quantidade: ")
    try:
        service.ajustar(codigo, nova_qtd)
        print("✏️  Quantidade ajustada.")
        imprimir_alertas(service)
    except Exception as e:
        print(f"❌ {e}")

def menu():
    service = EstoqueService()
    service.carregar_estoque()

    while True:
        print("\n=== MENU ESTOQUE ===")
        print("1 - Listar produtos")
        print("2 - Adicionar produto")
        print("3 - Remover produto")
        print("4 - Entrada de estoque (somar)")
        print("5 - Saída de estoque (subtrair)")
        print("6 - Atualizar quantidade (ajuste)")
        print("7 - Verificar alertas de estoque baixo")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            imprimir_produtos(service)
        elif opcao == "2":
            cadastrar_produto(service)
        elif opcao == "3":
            remover_produto(service)
        elif opcao == "4":
            movimentar_entrada(service)
        elif opcao == "5":
            movimentar_saida(service)
        elif opcao == "6":
            ajustar_quantidade(service)
        elif opcao == "7":
            imprimir_alertas(service)
        elif opcao == "0":
            print("Até mais! 👋")
            break
        else:
            print("Opção inválida, tente novamente.")

if __name__ == "__main__":
    menu()
