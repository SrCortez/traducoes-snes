"""Confere o catalogo.json: formato, endereços, tamanho e SHA-256 de cada download. Só biblioteca padrão."""
import hashlib
import json
import re
import sys
import urllib.request
from pathlib import Path
from urllib.parse import urlsplit

HOSTS = {"github.com", "objects.githubusercontent.com", "release-assets.githubusercontent.com",
         "raw.githubusercontent.com"}
TAMANHO_MAXIMO = 16 * 1024 * 1024
TEXTOS = ("jogo", "crcRom", "grupo", "pagina", "autorizacao")
# Versão e progresso podem faltar numa ficha que só avisa (a origem nem sempre diz); com download, são obrigatórios.


def endereco_permitido(url):
    partes = urlsplit(url)
    return partes.scheme == "https" and partes.netloc in HOSTS


class SoHostsPermitidos(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not endereco_permitido(newurl):
            raise ValueError(f"redireciona para endereço fora da lista: {urlsplit(newurl).netloc}")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def baixar(url, limite):
    with urllib.request.build_opener(SoHostsPermitidos).open(url, timeout=60) as r:
        return r.read(limite + 1)


def conferir_download(d, baixar):
    if not isinstance(d, dict):
        return ["download precisa ser um objeto"]
    erros = []
    url, tamanho, soma = d.get("url"), d.get("bytes"), d.get("sha256")
    if not isinstance(url, str) or not endereco_permitido(url):
        erros.append("url precisa ser https e de um endereço da lista")
    if type(tamanho) is not int or not 0 < tamanho <= TAMANHO_MAXIMO:
        erros.append(f"bytes precisa estar entre 1 e {TAMANHO_MAXIMO}")
    if not isinstance(soma, str) or not re.fullmatch(r"[0-9a-f]{64}", soma):
        erros.append("sha256 precisa ter 64 caracteres, em minúsculas")
    if d.get("tipo") not in ("bps", "ips", "zip"):
        erros.append("tipo precisa ser bps, ips ou zip")
    if erros:
        return erros
    try:
        dados = baixar(url, tamanho)
    except Exception as e:
        return [f"não consegui baixar: {e}"]
    if len(dados) != tamanho:
        return ["o tamanho do arquivo não confere"]
    if hashlib.sha256(dados).hexdigest() != soma:
        return ["o SHA-256 do arquivo não confere"]
    return []


def conferir(catalogo, baixar=baixar):
    if not isinstance(catalogo, dict) or catalogo.get("formato") != 1:
        return ["formato precisa ser 1"]
    erros = []
    hosts = catalogo.get("hosts")
    if not isinstance(hosts, list) or not all(isinstance(h, str) for h in hosts) or set(hosts) != HOSTS:
        erros.append("hosts precisa ser igual à lista deste script")
    itens = catalogo.get("traducoes")
    if not isinstance(itens, list):
        return erros + ["traducoes precisa ser uma lista"]
    for n, t in enumerate(itens, 1):
        if not isinstance(t, dict):
            erros.append(f"item {n}: precisa ser um objeto")
            continue
        falhas = [f"falta {c}" for c in TEXTOS if not isinstance(t.get(c), str) or not t[c].strip()]
        if not re.fullmatch(r"[0-9A-F]{8}", str(t.get("crcRom", ""))):
            falhas.append("crcRom precisa ter 8 caracteres hexadecimais, em maiúsculas")
        if t.get("semCabecalho") is not True:
            falhas.append("semCabecalho precisa ser true")
        com_download = "download" in t
        if "versao" in t or com_download:
            if not isinstance(t.get("versao"), str) or not t["versao"].strip():
                falhas.append("falta versao")
        if "progresso" in t or com_download:
            if type(t.get("progresso")) is not int or not 0 <= t["progresso"] <= 100:
                falhas.append("progresso precisa estar entre 0 e 100")
        if not str(t.get("pagina", "")).startswith("https://"):
            falhas.append("pagina precisa ser https")
        if "download" in t:
            if not re.match(r"(própria|autorizad[oa])($|[ :,(])", str(t.get("autorizacao", "")).strip(), re.IGNORECASE):
                falhas.append("download sem autorização do grupo")
            else:
                falhas += conferir_download(t["download"], baixar)
        erros += [f"item {n} ({t.get('jogo', '?')}): {f}" for f in falhas]
    return erros


def main():
    caminho = Path(__file__).resolve().parent.parent / "catalogo.json"
    try:
        catalogo = json.loads(caminho.read_text(encoding="utf-8"))
    except ValueError as e:
        print(f"catalogo.json não é um JSON válido: {e}")
        return 1
    erros = conferir(catalogo)
    for e in erros:
        print(e)
    if not erros:
        print(f"Catálogo certo: {len(catalogo['traducoes'])} tradução(ões).")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
