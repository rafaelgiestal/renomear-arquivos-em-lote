"""Renomeia arquivos em lote, com prévia antes de mexer em qualquer coisa.

Exemplos:
    python renomear.py "C:/Fotos/Viagem" --prefixo "viagem_" --numerar
    python renomear.py ./notas --trocar "NF-" "Nota " --sem-acentos --minusculas
    python renomear.py ./docs --extensao pdf --numerar --inicio 100 --aplicar

Sem --aplicar ele só mostra o que faria. Com --aplicar, renomeia e grava um
arquivo desfazer_renomeacao.csv na pasta, para você voltar atrás se precisar.
Para desfazer: python renomear.py ./docs --desfazer
"""
import argparse
import csv
import os
import re
import sys
import unicodedata

LOG = "desfazer_renomeacao.csv"


def sem_acentos(txt):
    return "".join(c for c in unicodedata.normalize("NFD", txt) if unicodedata.category(c) != "Mn")


def novo_nome(nome, args, n):
    base, ext = os.path.splitext(nome)
    if args.trocar:
        base = base.replace(args.trocar[0], args.trocar[1])
    if args.regex:
        base = re.sub(args.regex[0], args.regex[1], base)
    if args.sem_acentos:
        base = sem_acentos(base)
    if args.espacos:
        base = re.sub(r"\s+", args.espacos, base.strip())
    if args.minusculas:
        base, ext = base.lower(), ext.lower()
    if args.numerar:
        num = str(n).zfill(args.digitos)
        base = f"{num}" if args.so_numero else f"{base}_{num}"
    return f"{args.prefixo}{base}{args.sufixo}{ext}"


def listar(pasta, extensao):
    arqs = [f for f in os.listdir(pasta) if os.path.isfile(os.path.join(pasta, f)) and f != LOG]
    if extensao:
        exts = {"." + e.lower().lstrip(".") for e in extensao.split(",")}
        arqs = [f for f in arqs if os.path.splitext(f)[1].lower() in exts]
    return sorted(arqs, key=lambda s: s.lower())


def desfazer(pasta):
    caminho = os.path.join(pasta, LOG)
    if not os.path.exists(caminho):
        sys.exit("Não achei o arquivo " + LOG + " nessa pasta.")
    with open(caminho, encoding="utf-8") as f:
        linhas = list(csv.reader(f))[1:]
    for antigo, novo in reversed(linhas):
        if os.path.exists(os.path.join(pasta, novo)):
            os.rename(os.path.join(pasta, novo), os.path.join(pasta, antigo))
    os.remove(caminho)
    print(f"{len(linhas)} arquivo(s) voltaram ao nome original.")


def main(argv=None):
    p = argparse.ArgumentParser(description="Renomeia arquivos em lote com prévia.")
    p.add_argument("pasta")
    p.add_argument("--extensao", help="só esses tipos, ex.: jpg,png")
    p.add_argument("--prefixo", default="")
    p.add_argument("--sufixo", default="")
    p.add_argument("--trocar", nargs=2, metavar=("DE", "PARA"))
    p.add_argument("--regex", nargs=2, metavar=("PADRAO", "TROCA"))
    p.add_argument("--sem-acentos", action="store_true")
    p.add_argument("--minusculas", action="store_true")
    p.add_argument("--espacos", metavar="CARACTERE", help='troca espaços por esse caractere, ex.: "_"')
    p.add_argument("--numerar", action="store_true", help="acrescenta 001, 002...")
    p.add_argument("--so-numero", action="store_true", help="o nome vira só o número (com prefixo/sufixo)")
    p.add_argument("--inicio", type=int, default=1)
    p.add_argument("--digitos", type=int, default=3)
    p.add_argument("--aplicar", action="store_true", help="renomeia de verdade")
    p.add_argument("--desfazer", action="store_true")
    args = p.parse_args(argv)

    if not os.path.isdir(args.pasta):
        sys.exit("Pasta não encontrada: " + args.pasta)
    if args.desfazer:
        return desfazer(args.pasta)

    arqs = listar(args.pasta, args.extensao)
    plano, destinos = [], set()
    for i, a in enumerate(arqs):
        n = novo_nome(a, args, args.inicio + i)
        if n in destinos:
            sys.exit(f"Dois arquivos ficariam com o nome {n}. Use --numerar.")
        destinos.add(n)
        if n != a:
            plano.append((a, n))

    existentes = set(arqs) - {a for a, _ in plano}
    conflito = [n for _, n in plano if n in existentes]
    if conflito:
        sys.exit("Já existe arquivo com o nome: " + ", ".join(conflito[:5]))

    if not plano:
        print("Nada para renomear.")
        return
    for a, n in plano:
        print(f"{a}  ->  {n}")
    if not args.aplicar:
        print(f"\nPrévia de {len(plano)} arquivo(s). Rode de novo com --aplicar para renomear.")
        return

    # renomeia em duas etapas para não haver choque entre nomes trocados entre si
    temp = []
    for k, (a, n) in enumerate(plano):
        t = f".__tmp_{k}__"
        os.rename(os.path.join(args.pasta, a), os.path.join(args.pasta, t))
        temp.append((t, n))
    for t, n in temp:
        os.rename(os.path.join(args.pasta, t), os.path.join(args.pasta, n))
    with open(os.path.join(args.pasta, LOG), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["nome_original", "nome_novo"])
        w.writerows(plano)
    print(f"\n{len(plano)} arquivo(s) renomeados. Para voltar: --desfazer")


if __name__ == "__main__":
    main()
