import json
import re
import urllib.parse
from datetime import datetime, timezone
from html import escape
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
ARQUIVO_MAQUINAS = BASE_DIR / "maquinas.js"
ARQUIVO_FEED = BASE_DIR / "feed.xml"
ARQUIVO_SITEMAP = BASE_DIR / "sitemap.xml"
SITE_URL = "https://agrogiro-multmarcas.com.br"

PAGINAS_CATEGORIAS = [
    "",
    "tratores-usados.html",
    "tratores-massey-ferguson.html",
    "tratores-valtra.html",
    "colheitadeiras-usadas.html",
    "plantadeiras-usadas.html",
    "pulverizadores-jacto.html",
    "implementos-tatu-marchesan.html",
    "implementos-usados.html",
    "politica.html",
]


def ler_maquinas() -> list:
    conteudo = ARQUIVO_MAQUINAS.read_text(encoding="utf-8")
    conteudo = re.sub(r"(?m)^\s*//.*$", "", conteudo)
    bloco = conteudo[conteudo.find("[") : conteudo.rfind("]") + 1]
    bloco = re.sub(r'("ano"\s*:\s*)(\d{4}\s*/\s*\d{4})', r'\1"\2"', bloco)
    bloco = re.sub(r",\s*([}\]])", r"\1", bloco)
    return json.loads(bloco)


def normalizar_titulo(titulo: str) -> str:
    limpo = " ".join(titulo.strip().split())
    if limpo.isupper():
        return limpo.title()
    return limpo


def normalizar_marca_nome(marca: str) -> str:
    limpa = " ".join(str(marca or "AgroGiro").strip().split())
    if limpa.lower() == "massey fergunson":
        return "Massey Ferguson"
    return limpa


def formatar_regiao_curta(local: str) -> str:
    texto = " ".join(str(local or "Brasil").strip().split())
    texto = re.sub(r"^Regi[aã]o\s+de\s+", "", texto, flags=re.IGNORECASE)
    return texto or "Brasil"


def url_foto(rel: str) -> str:
    limpo = rel.strip().lstrip("./")
    if limpo.startswith(("http://", "https://")):
        return limpo
    return f"{SITE_URL}/{urllib.parse.quote(limpo)}"


def gerar_feed_e_sitemap():
    maquinas = ler_maquinas()
    itens = []
    urls_sitemap = []
    hoje = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    for pag in PAGINAS_CATEGORIAS:
        loc = f"{SITE_URL}/{pag}" if pag else f"{SITE_URL}/"
        prio = "1.0" if not pag else ("0.4" if pag == "politica.html" else "0.8")
        urls_sitemap.append(
            f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>{hoje}</lastmod>\n    <priority>{prio}</priority>\n  </url>"
        )

    for m in maquinas:
        mid = m["id"]
        nome_limpo = normalizar_titulo(m["nome"])
        marca_raw = normalizar_marca_nome(m.get("marca", "AgroGiro"))
        regiao_curta = formatar_regiao_curta(m.get("local", "Brasil"))
        ano_str = str(m.get("ano", "")).strip()

        # Título comercial enxuto com modelo, ano e região para buscas locais/nacionais
        base_titulo = nome_limpo
        if ano_str and ano_str not in base_titulo:
            base_titulo = f"{base_titulo} ({ano_str})"
        if regiao_curta and regiao_curta.lower() not in base_titulo.lower():
            candidato = f"{base_titulo} - {regiao_curta}"
            if len(candidato) <= 150:
                base_titulo = candidato

        nome = escape(base_titulo)
        marca = escape(marca_raw)
        tipo = escape(str(m.get("tipo", "Implementos")).strip())
        ano = escape(ano_str)
        horas = f", {m['horas']} horas" if m.get("horas") else ""
        local = escape(str(m.get("local", "Brasil")).strip())
        preco = f"{float(m['preco']):.2f} BRL"

        imgs = [url_foto(p) for p in m.get("imagens", []) if p]
        if not imgs:
            continue

        extras = "\n".join(
            f"      <g:additional_image_link>{escape(u)}</g:additional_image_link>"
            for u in imgs[1:6]
        )
        extras_bloco = f"\n{extras}" if extras else ""

        desc = escape(
            f"{nome_limpo} usado à venda com foco em Bauru, Marília, Ourinhos, Itaporanga, "
            f"Franca, Jaboticabal (SP) e todo o Brasil. Marca {marca_raw}, ano {ano}{horas}, "
            f"localizado na {m.get('local', 'Brasil')}. Negociação direta pelo WhatsApp na AgroGiro."
        )

        itens.append(
            f"""    <item>
      <g:id>AGROGIRO-{mid}</g:id>
      <g:title>{nome}</g:title>
      <g:description>{desc}</g:description>
      <g:link>{SITE_URL}/?id={mid}</g:link>
      <g:image_link>{escape(imgs[0])}</g:image_link>{extras_bloco}
      <g:availability>in_stock</g:availability>
      <g:price>{preco}</g:price>
      <g:condition>used</g:condition>
      <g:brand>{marca}</g:brand>
      <g:identifier_exists>false</g:identifier_exists>
      <g:google_product_category>112</g:google_product_category>
      <g:product_type>Máquinas Agrícolas Usadas &gt; {tipo}</g:product_type>
      <g:shipping>
        <g:country>BR</g:country>
        <g:service>Retirada no local / Frete a combinar</g:service>
        <g:price>0.00 BRL</g:price>
      </g:shipping>
    </item>"""
        )

        urls_sitemap.append(
            f"  <url>\n    <loc>{SITE_URL}/?id={mid}</loc>\n    <lastmod>{hoje}</lastmod>\n    <priority>0.9</priority>\n  </url>"
        )

    xml_feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss xmlns:g="http://base.google.com/ns/1.0" version="2.0">
  <channel>
    <title>AgroGiro Máquinas Agrícolas Usadas</title>
    <link>{SITE_URL}/</link>
    <description>Máquinas agrícolas usadas à venda em Bauru, Marília, Ourinhos, Itaporanga, Franca, Jaboticabal (SP) e todo o Brasil com preço real: tratores, colheitadeiras, plantadeiras, pulverizadores e implementos. Negocie direto no WhatsApp.</description>

{chr(10).join(itens)}

  </channel>
</rss>
"""
    ARQUIVO_FEED.write_text(xml_feed, encoding="utf-8")

    xml_sitemap = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{chr(10).join(urls_sitemap)}
</urlset>
"""
    ARQUIVO_SITEMAP.write_text(xml_sitemap, encoding="utf-8")
    print(f"[OK] feed.xml e sitemap.xml atualizados com {len(itens)} máquinas ativas.")


if __name__ == "__main__":
    gerar_feed_e_sitemap()
