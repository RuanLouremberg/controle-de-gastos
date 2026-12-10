# 🏆 Desafios

Escolha **um** desafio, crie uma branch para ele e abra um Pull Request.
Nome da branch: `desafio/seu-nome-numero` → exemplo: `desafio/ana-03`

Antes de abrir o PR: rode `python app.py`, teste no navegador e rode `python test_app.py`.

---

## 🟢 Nível 1 — Aquecimento (só HTML/CSS)

**01. Nova categoria**
Adicione a categoria "Saúde" (ou outra) na lista `CATEGORIAS`.
📁 `app.py`

**02. Cor por categoria**
Faça cada categoria ter uma cor diferente na tabela.
💡 Dica: `<span class="etiqueta {{ gasto['categoria'] }}">` e crie as classes no CSS.
📁 `templates/gastos.html`, `static/style.css`

**03. Tema escuro**
Crie um tema escuro mudando as variáveis do `:root` dentro de `@media (prefers-color-scheme: dark)`.
📁 `static/style.css`

**04. Rodapé**
Adicione um rodapé com o nome da turma em **todas** as páginas, mexendo em **um arquivo só**.
💡 Dica: qual template todo mundo herda?
📁 `templates/base.html`

---

## 🟡 Nível 2 — Python + Jinja

**05. Filtro por categoria (GET com parâmetro)**
`/gastos?categoria=Lazer` deve mostrar só os gastos de Lazer. Coloque links ou um `<select>` em cima da tabela.
💡 Dica: `request.args.get("categoria")` e `WHERE categoria = ?`
📁 `app.py`, `templates/gastos.html`

**06. Total por categoria**
Mostre uma segunda tabela com quanto foi gasto em cada categoria.
💡 Dica: `SELECT categoria, SUM(valor) FROM gastos GROUP BY categoria`
📁 `app.py`, `templates/gastos.html`

**07. Maior gasto**
Mostre em destaque qual foi o maior gasto.
💡 Dica: `max(gastos, key=lambda g: g["valor"])` ou `ORDER BY valor DESC LIMIT 1`
📁 `app.py`, `templates/gastos.html`

**08. Busca**
Uma caixa de busca que procura pela descrição.
💡 Dica: `WHERE descricao LIKE ?` com `f"%{texto}%"`
📁 `app.py`, `templates/gastos.html`

**09. API JSON**
Crie `GET /api/gastos` que devolve os gastos em JSON (como fizemos no Cartão do Gamer).
💡 Dica: `jsonify([dict(g) for g in gastos])`
📁 `app.py`

---

## 🔴 Nível 3 — Novo POST

**10. Excluir gasto**
Um botão "Excluir" em cada linha da tabela.
💡 Dica: um `<form method="post" action="/gastos/{{ gasto['id'] }}/excluir">` em cada linha e uma rota nova com `DELETE FROM gastos WHERE id = ?`
📁 `app.py`, `templates/gastos.html`

**11. Limite mensal**
Defina um limite (ex.: R$ 500). Se o total passar dele, mostre um aviso vermelho.
📁 `app.py`, `templates/gastos.html`, `static/style.css`

**12. Editar gasto**
Uma página para editar um gasto existente.
💡 Dica: `GET /gastos/<id>/editar` mostra o formulário preenchido, `POST /gastos/<id>/editar` faz `UPDATE`.
📁 `app.py`, novo `templates/editar.html`

**13. Escreva um teste**
Escolha uma das funcionalidades acima e adicione um teste para ela no `test_app.py`.
📁 `test_app.py`

---

## ⭐ Livre

Tem uma ideia melhor? Abra uma **Issue** no GitHub explicando a ideia, espere o OK e faça.
