import json
from pathlib import Path
from typing import Dict, List, Optional
from models import Produto

ARQUIVO_PADRAO = "estoque.json"
LIMITE_MINIMO_PADRAO = 5

class EstoqueService:
    def __init__(self, arquivo: str = ARQUIVO_PADRAO, minimo_alerta: int = LIMITE_MINIMO_PADRAO):
        self.arquivo = Path(arquivo)
        self.minimo_alerta = minimo_alerta
        self.produtos: Dict[str, Produto] = {}

    # ---------- Persistência ----------
    def carregar_estoque(self):
        if not self.arquivo.exists():
            self.salvar_estoque()
            return
        try:
            with open(self.arquivo, "r", encoding="utf-8") as f:
                dados = json.load(f)
            # Aceita dois formatos: {"produtos": [...]} ou dicionário {codigo: {...}} ou lista direta
            produtos_list = []
            if isinstance(dados, dict) and "produtos" in dados and isinstance(dados["produtos"], list):
                produtos_list = dados["produtos"]
            elif isinstance(dados, dict):
                produtos_list = list(dados.values())
            elif isinstance(dados, list):
                produtos_list = dados
            else:
                produtos_list = []

            self.produtos = {}
            for item in produtos_list:
                try:
                    p = Produto.from_dict(item)
                    self.produtos[p.codigo] = p  # garante unicidade por código
                except Exception:
                    continue
        except json.JSONDecodeError:
            self.produtos = {}
            self.salvar_estoque()

    def salvar_estoque(self):
        dados = {codigo: p.to_dict() for codigo, p in self.produtos.items()}
        with open(self.arquivo, "w", encoding="utf-8") as f:
            json.dump(dados, f, indent=2, ensure_ascii=False)

    # ---------- CRUD ----------
    def listar_produtos(self) -> List[Produto]:
        return sorted(self.produtos.values(), key=lambda p: p.nome.lower())

    def buscar_por_codigo(self, codigo: str) -> Optional[Produto]:
        return self.produtos.get(codigo.upper())  # tolerante a minúsculas

    def adicionar_produto(self, produto: Produto):
        if produto.codigo in self.produtos:
            raise ValueError("Já existe um produto com esse código.")
        self.produtos[produto.codigo] = produto
        self.salvar_estoque()

    def remover_produto(self, codigo: str):
        codigo = codigo.upper()
        if codigo not in self.produtos:
            raise ValueError("Produto não encontrado para remoção.")
        del self.produtos[codigo]
        self.salvar_estoque()

    # ---------- Movimentações ----------
    def entrada(self, codigo: str, quantidade: int):
        produto = self.buscar_por_codigo(codigo)
        if not produto:
            raise ValueError("Produto não encontrado.")
        produto.entrada_estoque(quantidade)
        self.salvar_estoque()

    def saida(self, codigo: str, quantidade: int):
        produto = self.buscar_por_codigo(codigo)
        if not produto:
            raise ValueError("Produto não encontrado.")
        produto.saida_estoque(quantidade)
        self.salvar_estoque()

    def ajustar(self, codigo: str, nova_qtd: int):
        produto = self.buscar_por_codigo(codigo)
        if not produto:
            raise ValueError("Produto não encontrado.")
        produto.ajustar_estoque(nova_qtd)
        self.salvar_estoque()

    # ---------- Alertas ----------
    def produtos_com_estoque_baixo(self) -> List[Produto]:
        return [p for p in self.produtos.values() if p.alerta_estoque_baixo(self.minimo_alerta)]
