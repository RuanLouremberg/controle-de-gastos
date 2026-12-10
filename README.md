# 💸 Controle de Gastos — Aula 2

Site em **Python (Flask) + HTML + CSS** que salva gastos num banco **SQLite**.

| Rota | Método | O que faz |
|------|--------|-----------|
| `/` | GET | Mostra o formulário de cadastro |
| `/gastos` | POST | Recebe o formulário, valida e salva no banco |
| `/gastos` | GET | Mostra todos os gastos numa tabela, com o total |

## Como rodar

```bash
# 1. Baixe o projeto (troque pelo link do repositório da turma)
git clone https://github.com/USUARIO/controle-de-gastos.git
cd controle-de-gastos

# 2. Crie e ative o ambiente virtual
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # Mac / Linux

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Rode o site
python app.py
```

Abra http://127.0.0.1:5000 no navegador.

Para rodar os testes: `python test_app.py`

## Estrutura

```
controle-de-gastos/
├── app.py            ← rotas e banco de dados (Python)
├── test_app.py       ← teste automático
├── requirements.txt  ← bibliotecas que o projeto precisa
├── .gitignore        ← arquivos que o Git deve ignorar
├── templates/
│   ├── base.html     ← "molde" com topo e mensagens (as outras páginas herdam dele)
│   ├── index.html    ← formulário (GET /)
│   └── gastos.html   ← tabela (GET /gastos)
└── static/
    └── style.css     ← visual
```

## Como contribuir (fluxo da turma)

1. `git checkout main` e `git pull` — pegue a versão mais nova
2. `git checkout -b desafio/seu-nome-o-que-vai-fazer` — crie sua branch
3. Programe, teste (`python test_app.py`) e faça commits pequenos
4. `git push -u origin desafio/seu-nome-o-que-vai-fazer`
5. No GitHub, abra um **Pull Request** para a `main`
6. Espere a revisão, corrija o que pedirem, e o professor faz o merge

**Nunca** faça commit direto na `main`.

Os desafios estão em [DESAFIOS.md](DESAFIOS.md).
