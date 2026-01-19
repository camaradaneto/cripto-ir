def calcular_resultado(operacoes):
    posicao = {}
    resultados = []

    for op in operacoes:
        ativo = op["ativo"]
        qtd = op["quantidade"]
        preco = op["preco"]
        tipo = op["tipo"]

        if ativo not in posicao:
            posicao[ativo] = {"qtd": 0, "pm": 0}

        p = posicao[ativo]

        if tipo == "COMPRA":
            total = p["qtd"] * p["pm"] + qtd * preco
            p["qtd"] += qtd
            p["pm"] = total / p["qtd"]

        else:  # VENDA
            lucro = (preco - p["pm"]) * qtd
            p["qtd"] -= qtd
            resultados.append({
                "ativo": ativo,
                "quantidade": qtd,
                "preco_medio": round(p["pm"], 2),
		"imposto": calcular_ir(lucro),

def calcular_ir(lucro):
    return round(lucro * 0.15, 2) if lucro > 0 else 0
