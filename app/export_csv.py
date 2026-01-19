import csv

def exportar_csv(dados, path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=dados[0].keys())
        w.writeheader()
        w.writerows(dados)
