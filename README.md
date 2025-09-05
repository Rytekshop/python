# 🛒 RytekShop – Sistema de Gestão de Estoque

## 👥 Equipe
- AUGUSTO OLIVEIRA CODO DE SOUSA – 562080  
- FELIPE DE OLIVEIRA CABRAL – 561720  
- GABRIEL TONELLI AVELINO DOS SANTOS – 564705  
- SOFIA BUERIS NETTO DE SOUZA – 565818  
- VINÍCIUS ADRIAN SIQUEIRA DE OLIVEIRA – 564962  

---

## 🚀 Como executar
1. Certifique-se de ter o **Python 3** instalado em sua máquina.  
2. Baixe este repositório (ou o arquivo ZIP `cp_RytekShop.zip`).  
3. Extraia os arquivos e abra a pasta no **Visual Studio Code**.  
4. No terminal integrado, entre na pasta do projeto:  
   ```bash
   cd cp_RytekShop
   ```
5. Execute o programa:  
   ```bash
   python main.py
   ```
   > Em alguns sistemas pode ser necessário usar `python3 main.py`.

---

## 📦 Funcionalidades
- **Cadastro de Produtos** com: nome, código **(único e padronizado em MAIÚSCULO)**, categoria, quantidade, preço, descrição e fornecedor.
- **Gestão de Estoque**: entrada, saída, ajuste manual e remoção de produto.
- **Alerta de Estoque Baixo**: identifica itens com quantidade menor ou igual ao limite mínimo (padrão: 5).
- **Persistência em Arquivo**: todas as alterações são salvas automaticamente em `estoque.json`.

---

## 📝 Observações importantes
- **CÓDIGOS SEMPRE EM MAIÚSCULO**: o sistema já converte para maiúsculo quando você digita no terminal e também dentro do código (garantia dupla).
- Entradas/saídas devem ser **maiores que zero** e o sistema **impede estoque negativo**.
- A listagem mostra os produtos em tabela, com preço formatado.

---

## 📂 Estrutura do Projeto
```
cp_RytekShop/
├─ main.py        # Menu e interação com o usuário
├─ models.py      # Classe Produto e validações
├─ services.py    # Regras de negócio e persistência
├─ utils.py       # Formatação de moeda
└─ estoque.json   # Base de dados (é criado/atualizado automaticamente)
```
