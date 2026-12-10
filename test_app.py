# Teste automático: roda o site "de mentira", sem abrir o navegador.
# Rode com:  python test_app.py
import os
import tempfile

import app as projeto

projeto.BANCO = os.path.join(tempfile.mkdtemp(), "teste.db")  # banco separado, não mexe no seu gastos.db
projeto.criar_tabela()
cliente = projeto.app.test_client()

# 1. A página do formulário abre
assert cliente.get("/").status_code == 200

# 2. Cadastrar um gasto válido redireciona e aparece na tabela
resposta = cliente.post("/gastos", data={
    "descricao": "Pizza", "categoria": "Alimentação", "valor": "42,50", "data": "2026-12-01",
}, follow_redirects=True)
assert "Pizza" in resposta.get_data(as_text=True)
assert "R$ 42.50" in resposta.get_data(as_text=True)

# 3. Valor inválido não é salvo
cliente.post("/gastos", data={"descricao": "Erro", "categoria": "Lazer", "valor": "-5", "data": "2026-12-01"})
assert "Erro" not in cliente.get("/gastos").get_data(as_text=True)

# 4. Categoria que não existe não é salva
cliente.post("/gastos", data={"descricao": "Hack", "categoria": "Inventada", "valor": "10", "data": "2026-12-01"})
assert "Hack" not in cliente.get("/gastos").get_data(as_text=True)

print("Todos os testes passaram! ✅")
