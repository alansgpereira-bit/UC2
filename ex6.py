# Lista de usuários fornecida
usuarios = [ 
    {"id": 1, "nome": "Ana", "email": "ana@email.com", "ativo": True}, 
    {"id": 2, "nome": "Beatriz", "email": "bea@email.com", "ativo": False}, 
    {"id": 3, "nome": "Carlos", "email": "car@email.com", "ativo": True} 
]

# 1. Criamos a lista vazia para armazenar os e-mails ativos
emails_ativos = []

# 2. Laço 'for' para percorrer cada dicionário (usuário) da lista
for i in usuarios:
    # 3. Verificamos se a chave "ativo" é True
    if i["ativo"]:
        # 4. Se for True, adicionamos o e-mail na nossa lista
        emails_ativos.append(i["email"])

# 5. Imprimimos a lista final de e-mails ativos
print(emails_ativos)