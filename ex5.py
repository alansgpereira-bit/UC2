usuarios = [ 
{"id": 1, "nome": "Ana", "email": "ana@email.com", "ativo": True}, 
{"id": 2, "nome": "Beatriz", "email": "bea@email.com", "ativo": False}, 
{"id": 3, "nome": "Carlos", "email": "car@email.com", "ativo": True} 
]

emails_ativos =[]
for i in range(len(usuarios)):
    if usuarios[i]["ativo"] == True:
        emails_ativos.append(usuarios[i]["email"])
        i+1
    else:
        print(emails_ativos)    