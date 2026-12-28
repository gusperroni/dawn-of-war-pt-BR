"""Tradução PT-BR de Warhammer 40,000: Dawn of War e Winter Assault (v1.51).

Lê os textos em inglês da sua instalação, troca cada um pela tradução em traducao/*.jsonl
e regrava os arquivos .ucs. Nenhum arquivo ou texto original do jogo faz parte deste projeto.

  python dow_ptbr.py                          menu
  python dow_ptbr.py instalar | desinstalar | verificar   [--jogo PASTA]
  python dow_ptbr.py exportar revisao.csv     planilha inglês/português, para revisar
"""
import argparse
import csv
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys

VERSAO = "1.0.0"
TITULO = "Tradução PT-BR de Dawn of War"
PASTA_BACKUP = "_backup_ptbr"
CONGELADO = getattr(sys, "frozen", False)
AQUI = os.path.dirname(os.path.abspath(__file__))
TRADUCAO = os.path.join(getattr(sys, "_MEIPASS", AQUI), "traducao")

# arquivo de tradução -> arquivo de textos do jogo
UCS = {
    "engine": os.path.join("Engine", "Locale", "English", "Engine.ucs"),
    "w40k": os.path.join("W40k", "Locale", "English", "W40k.ucs"),
    "wxp": os.path.join("WXP", "Locale", "English", "WXP.ucs"),
}
OPCIONAIS = {"wxp"}  # só existe com o Winter Assault instalado

PLACEHOLDER = re.compile(r"%\d+[A-Za-z0-9_]*%|%%")


class Erro(Exception):
    pass


# --- pasta do jogo -----------------------------------------------------------

def e_o_jogo(pasta):
    return os.path.isfile(os.path.join(pasta, "W40k.exe"))


def bibliotecas_steam():
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam") as chave:
            steam = winreg.QueryValueEx(chave, "SteamPath")[0]
    except (ImportError, OSError):
        return []
    pastas = [steam]
    try:
        with open(os.path.join(steam, "steamapps", "libraryfolders.vdf"), encoding="utf-8") as f:
            pastas += [p.replace("\\\\", "\\") for p in re.findall(r'"path"\s+"([^"]+)"', f.read())]
    except OSError:
        pass
    return pastas


def achar_jogo():
    """A pasta do programa (ou a de cima) e, depois, as bibliotecas da Steam."""
    pasta = os.path.dirname(os.path.abspath(sys.executable)) if CONGELADO else AQUI
    opcoes = [os.getcwd(), pasta, os.path.dirname(pasta)]
    opcoes += [os.path.join(b, "steamapps", "common", "Dawn of War Gold") for b in bibliotecas_steam()]
    return next((os.path.normpath(p) for p in opcoes if e_o_jogo(p)), None)


def exigir_jogo_fechado():
    if os.name != "nt":
        return
    saida = subprocess.run(["tasklist"], capture_output=True, text=True, errors="replace").stdout.lower()
    for nome in ("W40k.exe", "W40kWA.exe"):
        if nome.lower() in saida:
            raise Erro(f"{nome} está aberto. Salve, feche o jogo e tente de novo.")


# --- arquivos ----------------------------------------------------------------

def ler_ucs(caminho):
    """Lista de (id, texto); texto None nas linhas sem tabulação."""
    with open(caminho, "rb") as f:
        linhas = f.read().decode("utf-16").split("\r\n")
    if linhas[-1] == "":
        linhas.pop()
    return [tuple(linha.split("\t", 1)) if "\t" in linha else (linha, None) for linha in linhas]


def gravar_ucs(caminho, entradas):
    corpo = "".join((i if t is None else f"{i}\t{t}") + "\r\n" for i, t in entradas)
    temporario = caminho + ".tmp"
    with open(temporario, "wb") as f:
        f.write(b"\xff\xfe" + corpo.encode("utf-16-le"))
    os.replace(temporario, caminho)


def ler_traducao(nome):
    """{id: (assinatura do texto em inglês, texto em português)}"""
    with open(os.path.join(TRADUCAO, nome + ".jsonl"), encoding="utf-8") as f:
        registros = [json.loads(linha) for linha in f if linha.strip()]
    return {r["id"]: (r["antes_sha1"], r["texto"]) for r in registros}


def assinatura(texto):
    return hashlib.sha1(texto.encode("utf-8")).hexdigest()[:12]


def compativel(ingles, portugues):
    """O jogo depende dos códigos %...% e das tabulações: eles precisam ser os mesmos."""
    return (sorted(PLACEHOLDER.findall(ingles)) == sorted(PLACEHOLDER.findall(portugues))
            and ingles.count("\t") == portugues.count("\t") and "\n" not in portugues)


# --- tradução ----------------------------------------------------------------

def situacao(entradas, traducao):
    """'inglês', 'traduzido' ou 'desconhecido', pela maioria dos textos."""
    ingles = portugues = 0
    for i, texto in entradas:
        if texto is not None and i in traducao:
            sha1, traduzido = traducao[i]
            ingles += assinatura(texto) == sha1
            portugues += texto == traduzido
    if ingles * 2 > len(traducao):
        return "inglês"
    return "traduzido" if portugues * 2 > len(traducao) else "desconhecido"


def traduzir(entradas, traducao):
    """Devolve (entradas traduzidas, [(id, motivo)] dos textos que ficaram como estavam)."""
    novas, avisos, vistos = [], [], set()
    for i, texto in entradas:
        if texto is not None and i in traducao:
            vistos.add(i)
            sha1, traduzido = traducao[i]
            if assinatura(texto) != sha1:
                avisos.append((i, "o texto original mudou"))
            elif not compativel(texto, traduzido):
                avisos.append((i, "códigos %...% diferentes do original"))
            else:
                texto = traduzido
        novas.append((i, texto))
    avisos += [(i, "não existe no jogo") for i in traducao if i not in vistos]
    return novas, avisos


def arquivos(jogo):
    """Pares (nome, caminho) dos textos presentes no jogo."""
    achados = []
    for nome, relativo in UCS.items():
        caminho = os.path.join(jogo, relativo)
        if os.path.isfile(caminho):
            achados.append((nome, caminho))
        elif nome in OPCIONAIS:
            print(f"[--]    {os.path.basename(relativo)}: não instalado")
        else:
            raise Erro(f"{relativo} não existe. O jogo precisa estar instalado em inglês.")
    return achados


def original(jogo, nome, caminho, traducao):
    """Entradas em inglês e se elas vieram do arquivo atual (e não do backup)."""
    entradas = ler_ucs(caminho)
    if situacao(entradas, traducao) == "inglês":
        return entradas, True
    copia = os.path.join(jogo, PASTA_BACKUP, os.path.basename(caminho))
    if os.path.isfile(copia):
        return ler_ucs(copia), False
    raise Erro(f"{os.path.basename(caminho)} não está no inglês original e não há backup. Na Steam, use "
               "Propriedades > Arquivos instalados > Verificar integridade e tente de novo. Nada foi alterado.")


# --- comandos ----------------------------------------------------------------

def instalar(jogo):
    prontos = []
    for nome, caminho in arquivos(jogo):  # tudo é conferido e montado antes de gravar
        traducao = ler_traducao(nome)
        entradas, do_jogo = original(jogo, nome, caminho, traducao)
        prontos.append((caminho, do_jogo, len(traducao), *traduzir(entradas, traducao)))
    pasta = os.path.join(jogo, PASTA_BACKUP)
    os.makedirs(pasta, exist_ok=True)
    for caminho, do_jogo, total, novas, avisos in prontos:
        arquivo = os.path.basename(caminho)
        if do_jogo:
            shutil.copy2(caminho, os.path.join(pasta, arquivo))
        gravar_ucs(caminho, novas)
        print(f"[ok]    {arquivo}: {total - len(avisos)} de {total} textos traduzidos")
        for i, motivo in avisos[:10]:
            print(f"[aviso] {arquivo}, texto {i}: {motivo}; ficou como estava")
        if len(avisos) > 10:
            print(f"[aviso] {arquivo}: mais {len(avisos) - 10} textos na mesma situação")
    print("\nPronto! O jogo está em português.")


def desinstalar(jogo):
    for nome, caminho in arquivos(jogo):
        arquivo = os.path.basename(caminho)
        copia = os.path.join(jogo, PASTA_BACKUP, arquivo)
        if situacao(ler_ucs(caminho), ler_traducao(nome)) == "inglês":
            print(f"[ok]    {arquivo}: já está em inglês")
        elif os.path.isfile(copia):
            shutil.copy2(copia, caminho)
            print(f"[ok]    {arquivo}: inglês original restaurado")
        else:
            print(f"[aviso] {arquivo}: sem backup. Use 'Verificar integridade' na Steam para voltar ao inglês")


def verificar(jogo):
    for nome, caminho in arquivos(jogo):
        print(f"{os.path.basename(caminho)}: {situacao(ler_ucs(caminho), ler_traducao(nome))}")


def exportar(jogo, destino):
    with open(destino, "w", encoding="utf-8-sig", newline="") as f:
        planilha = csv.writer(f, delimiter=";")
        planilha.writerow(["arquivo", "id", "inglês", "português"])
        for nome, caminho in arquivos(jogo):
            traducao = ler_traducao(nome)
            for i, texto in original(jogo, nome, caminho, traducao)[0]:
                if texto and texto.strip():
                    planilha.writerow([nome, i, texto, traducao.get(i, ("", ""))[1]])
    print(f"Planilha gravada em {destino}. Ela contém textos do jogo: use só para revisar, não publique.")


def menu():
    print("  1  Instalar a tradução\n  2  Desinstalar (voltar ao inglês)\n  3  Verificar\n  0  Sair\n")
    return {"1": "instalar", "2": "desinstalar", "3": "verificar"}.get(input("Escolha uma opção: ").strip())


def main(argv=None):
    parser = argparse.ArgumentParser(description=TITULO)
    parser.add_argument("comando", nargs="?", choices=["instalar", "desinstalar", "verificar", "exportar"],
                        help="o que fazer; sem isto, mostra um menu")
    parser.add_argument("destino", nargs="?", help="arquivo .csv (só para exportar)")
    parser.add_argument("--jogo", metavar="PASTA", help="pasta do jogo (onde fica o W40k.exe)")
    args = parser.parse_args(argv)
    if args.comando == "exportar" and not args.destino:
        parser.error("informe o arquivo .csv de destino")
    print(f"{TITULO} v{VERSAO}\n")
    try:
        jogo = args.jogo or achar_jogo()
        if not jogo and args.comando is None:
            jogo = input("Pasta do jogo (onde fica o W40k.exe): ").strip().strip('"')
        if not jogo or not e_o_jogo(jogo):
            raise Erro("Dawn of War não encontrado. Use --jogo para informar a pasta.")
        jogo = os.path.abspath(jogo)
        print(f"Jogo: {jogo}\n")
        comando = args.comando or menu()
        if comando == "verificar":
            verificar(jogo)
        elif comando == "exportar":
            exportar(jogo, args.destino)
        elif comando:
            exigir_jogo_fechado()
            {"instalar": instalar, "desinstalar": desinstalar}[comando](jogo)
    except Erro as e:
        print(f"\n[ERRO] {e}")
        return 1
    except PermissionError as e:
        print(f"\n[ERRO] Sem permissão para gravar em {e.filename}. Feche o jogo ou execute como administrador.")
        return 1
    return 0


if __name__ == "__main__":
    for saida in (sys.stdout, sys.stderr):
        saida.reconfigure(errors="replace")
    codigo = main()
    if CONGELADO and len(sys.argv) == 1:
        input("\nPressione Enter para fechar...")
    sys.exit(codigo)
