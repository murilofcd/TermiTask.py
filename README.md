# 📅 TermiTask — Agenda de Compromissos no Terminal

TermiTask é uma aplicação de linha de comando (CLI) desenvolvida em Python para o gerenciamento simplificado de compromissos. O projeto foi estruturado seguindo boas práticas de modularização, separando a lógica de negócios da interface de interação com o usuário, além de contar com validações robustas de entrada de dados.

## 🚀 Funcionalidades

- **Adicionar Compromissos:** Cadastro com validação de título (não permite vazios) e data/hora.
- **Listagem Inteligente:**
  - Visualização de **todos** os compromissos cadastrados.
  - Filtro para exibir apenas **compromissos futuros** (relevantes a partir do momento atual).
- **Ordenação Automática:** Os compromissos são exibidos em ordem cronológica automaticamente.
- **Remoção por ID:** Exclusão simples e segura de registros através de identificadores únicos.
- **Validação de Dados:** Tratamento de erros para formatos de data inválidos (`DD/MM/AAAA HH:MM`) e entradas numéricas incorretas no menu.

## 🛠️ Tecnologias Utilizadas

- **Python 3.x**
- **Biblioteca Nativa:** `datetime` (para manipulação, validação e ordenação de datas e horários).

## 📦 Estrutura do Projeto

O projeto é dividido em dois módulos principais:

- `agenda.py`: Contém a lógica de armazenamento, estrutura de dados (dicionários e listas), filtros, formatação e ordenação.
- `main.py`: Contém o menu interativo e gerencia o fluxo de execução do usuário.
