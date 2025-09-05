from dataclasses import dataclass, asdict

@dataclass
class Produto:
    nome: str
    codigo: str
    categoria: str
    quantidade_estoque: int
    preco: float
    descricao: str
    fornecedor: str

    def __post_init__(self):
        # força código em maiúsculo para padronizar
        self.codigo = self.codigo.upper().strip()
        if not self.nome.strip():
            raise ValueError("Nome do produto não pode ser vazio.")
        if not self.codigo:
            raise ValueError("Código do produto não pode ser vazio.")
        if self.quantidade_estoque < 0:
            raise ValueError("Quantidade em estoque não pode ser negativa.")
        if self.preco < 0:
            raise ValueError("Preço não pode ser negativo.")

    def entrada_estoque(self, quantidade: int):
        if quantidade <= 0:
            raise ValueError("A quantidade de entrada deve ser positiva.")
        self.quantidade_estoque += quantidade

    def saida_estoque(self, quantidade: int):
        if quantidade <= 0:
            raise ValueError("A quantidade de saída deve ser positiva.")
        if quantidade > self.quantidade_estoque:
            raise ValueError("Não há estoque suficiente para a saída informada.")
        self.quantidade_estoque -= quantidade

    def ajustar_estoque(self, nova_qtd: int):
        if nova_qtd < 0:
            raise ValueError("A quantidade ajustada não pode ser negativa.")
        self.quantidade_estoque = nova_qtd

    def alerta_estoque_baixo(self, minimo: int) -> bool:
        return self.quantidade_estoque <= minimo

    def to_dict(self) -> dict:
        return asdict(self)

    @staticmethod
    def from_dict(dados: dict) -> "Produto":
        return Produto(**dados)
