import html
import json
import re
import unicodedata
from datetime import datetime
from pathlib import Path
from urllib.parse import quote
from xml.sax.saxutils import escape as xml_escape

# ==============================================================================
# CONFIGURAÇÕES PRINCIPAIS - GERADOR SEO + SITEMAP + FEED.XML (AGROGIRO)
# ==============================================================================
BASE_DIR = Path(__file__).resolve().parent
ARQUIVO_MAQUINAS = BASE_DIR / "maquinas.js"
ARQUIVO_INDEX = BASE_DIR / "index.html"
PASTA_MAQUINAS = BASE_DIR / "maquinas"
ARQUIVO_SITEMAP = BASE_DIR / "sitemap.xml"
ARQUIVO_FEED_XML = BASE_DIR / "feed.xml"

SITE_URL = "https://agrogiro-multmarcas.com.br"
TELEFONE_PADRAO = "5516997854876"
EMAIL_PADRAO = "contato.agrogiro@gmail.com"

PAGINAS_CATEGORIA_ORDEM = [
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


# ==============================================================================
# 1. LEITURA DO maquinas.js E FUNÇÕES AUXILIARES
# ==============================================================================
def ler_catalogo_js(caminho: Path) -> list[dict]:
    if not caminho.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho}")

    conteudo = caminho.read_text(encoding="utf-8")
    conteudo = re.sub(r"(?m)^\s*//.*$", "", conteudo)

    inicio = conteudo.find("[")
    fim = conteudo.rfind("]")
    if inicio == -1 or fim == -1:
        raise ValueError("Não foi possível localizar o array de máquinas em maquinas.js")

    bloco = conteudo[inicio : fim + 1]
    bloco = re.sub(r'("ano"\s*:\s*)(\d{4}\s*/\s*\d{4})', r'\1"\2"', bloco)
    bloco = re.sub(r",\s*([}\]])", r"\1", bloco)
    return json.loads(bloco)


def normalizar_marca(marca: str) -> str:
    m = str(marca or "AgroGiro").strip()
    if m.lower() == "massey fergunson":
        return "Massey Ferguson"
    return m


def regiao_curta(local: str) -> str:
    limpa = re.sub(r"^Região de\s+", "", str(local or "Brasil"), flags=re.IGNORECASE).strip()
    return limpa or "Brasil"


def gerar_slug_maquina(maquina: dict) -> str:
    """Mantém o slug 100% idêntico à função gerarSlugMaquina() do index.html."""
    base = re.sub(r"\([^)]*\)", " ", str(maquina.get("nome") or "maquina")).strip()
    sem_acento = "".join(
        c for c in unicodedata.normalize("NFD", base) if unicodedata.category(c) != "Mn"
    )
    slug = re.sub(r"[^a-z0-9]+", "-", sem_acento.lower()).strip("-")
    slug = slug[:60].rstrip("-")
    return f"{slug or 'maquina'}-id{maquina['id']}.html"


def formatar_preco_inteiro(valor) -> str:
    return f"{int(round(float(valor))):,}".replace(",", ".")


def formatar_preco_centavos(valor) -> str:
    return f"R$ {formatar_preco_inteiro(valor)},00"


def normalizar_url_imagem_relativa(src: str) -> str:
    s = str(src or "").strip()
    if s.startswith(("http://", "https://")):
        return s
    return s.lstrip("./").lstrip("/")


def url_imagem_absoluta(src: str) -> str:
    rel = normalizar_url_imagem_relativa(src)
    if rel.startswith(("http://", "https://")):
        return rel
    return f"{SITE_URL}/{quote(rel, safe='/')}"


def url_imagem_relativa_subpasta(src: str) -> str:
    rel = normalizar_url_imagem_relativa(src)
    if rel.startswith(("http://", "https://")):
        return rel
    return f"../{quote(rel, safe='/')}"


def montar_origem_schema(local: str) -> dict:
    limpa = regiao_curta(local)
    match_uf = re.search(r"[-–/]\s*([A-Z]{2})$", limpa)
    uf = match_uf.group(1) if match_uf else "SP"
    cidade = re.sub(r"[-–/]\s*[A-Z]{2}$", "", limpa).strip() or "Bauru"
    return {
        "@type": "Place",
        "name": limpa,
        "address": {
            "@type": "PostalAddress",
            "addressLocality": cidade,
            "addressRegion": uf,
            "addressCountry": "BR",
        },
    }


def extrair_imagens(maquina: dict) -> list[str]:
    imgs = maquina.get("imagens")
    if isinstance(imgs, list) and imgs:
        return [str(i) for i in imgs if str(i).strip()]
    if maquina.get("imagem"):
        return [str(maquina["imagem"])]
    return ["imagens/logo.png.png"]


def montar_titulo_produto_limpo(nome: str, ano: str, local_curto: str) -> str:
    if ano and ano not in nome:
        return f"{nome} ({ano}) - {local_curto}"
    return f"{nome} - {local_curto}"


def montar_textos_equipamento(
    maquina: dict,
    nome: str,
    marca: str,
    ano: str,
    horas,
    local_curto: str,
    preco_fmt: str,
) -> tuple[str, str, str]:
    """
    Retorna (html_box_descricao, desc_meta_seo, desc_completa_schema_e_feed).
    Usa o campo opcional 'descricao' do maquinas.js quando preenchido;
    caso contrário, gera um texto limpo focado apenas na máquina e na sua localização real.
    """
    desc_custom = str(maquina.get("descricao") or "").strip()

    partes_ficha = [f"{nome}, marca {marca}, ano {ano}"]
    if horas:
        partes_ficha.append(f"com {horas} horas trabalhadas")
    partes_ficha.append(f"localizado em {local_curto}")
    resumo_ficha = ", ".join(partes_ficha) + "."

    texto_atendimento = (
        "Visita presencial na propriedade combinada diretamente com nossa equipe, "
        "além de fotos adicionais e vídeo do equipamento funcionando enviados pelo WhatsApp "
        "para compradores de todo o Brasil."
    )

    if desc_custom:
        paragrafos_custom = [
            f"<p>{html.escape(linha.strip())}</p>"
            for linha in desc_custom.splitlines()
            if linha.strip()
        ]
        html_box = "\n                ".join(
            paragrafos_custom + [f"<p>{html.escape(texto_atendimento)}</p>"]
        )
        desc_completa = (
            f"{nome} ({ano}) em {local_curto}. {desc_custom} "
            f"Valor: {preco_fmt}. Negociação direta pelo WhatsApp na AgroGiro."
        )
        desc_meta = f"{nome} ({ano}) em {local_curto} por {preco_fmt}. {desc_custom}"
        if len(desc_meta) > 160:
            desc_meta = desc_meta[:157].rstrip() + "..."
    else:
        html_box = (
            f"<p>{html.escape(resumo_ficha)} Equipamento usado disponível para negociação direta "
            f"pelo WhatsApp na AgroGiro.</p>\n"
            f"                <p>{html.escape(texto_atendimento)}</p>"
        )
        desc_completa = (
            f"{resumo_ficha} Preço: {preco_fmt}. "
            "Negociação direta pelo WhatsApp na AgroGiro com envio de fotos adicionais, "
            "vídeo funcionando e atendimento para todo o Brasil."
        )
        desc_meta = (
            f"{nome} usado em {local_curto}, ano {ano}"
            + (f", {horas}h" if horas else "")
            + f", por {preco_fmt}. Fotos reais e negociação direta pelo WhatsApp na AgroGiro."
        )

    return html_box, desc_meta, desc_completa


# ==============================================================================
# 2. GERAÇÃO DAS PÁGINAS HTML INDIVIDUAIS POR MÁQUINA (maquinas/<slug>.html)
# ==============================================================================
def montar_html_maquina(maquina: dict, slug: str, relacionadas: list[tuple[dict, str]]) -> str:
    nome = str(maquina.get("nome") or "Máquina Agrícola").strip()
    marca = normalizar_marca(maquina.get("marca"))
    tipo = str(maquina.get("tipo") or "Máquinas Agrícolas").strip()
    ano = str(maquina.get("ano") or "Consulte").strip()
    horas = maquina.get("horas")
    horas_txt = f"{horas}h" if horas else "Consulte"
    local_completo = str(maquina.get("local") or "Brasil").strip()
    local_curto = regiao_curta(local_completo)
    preco_num = float(maquina.get("preco") or 0)
    preco_int = formatar_preco_inteiro(preco_num)
    preco_fmt = formatar_preco_centavos(preco_num)

    url_canonica = f"{SITE_URL}/maquinas/{slug}"
    imagens_raw = extrair_imagens(maquina)
    imagens_abs = [url_imagem_absoluta(i) for i in imagens_raw]
    imagens_rel = [url_imagem_relativa_subpasta(i) for i in imagens_raw]
    img_principal_abs = imagens_abs[0]

    vendedor = maquina.get("vendedor") or {}
    tel_vendedor = str(vendedor.get("telefone") or "(16) 99785-4876").strip()
    email_vendedor = str(vendedor.get("email") or EMAIL_PADRAO).strip()
    tel_limpo = re.sub(r"\D", "", tel_vendedor) or TELEFONE_PADRAO
    if not tel_limpo.startswith("55"):
        tel_limpo = "55" + tel_limpo

    msg_whats = (
        f"Olá! Tenho interesse na máquina (ID: {maquina['id']}) {nome} "
        f"por R$ {preco_int}. Pode me dar mais detalhes?"
    )
    link_whats = f"https://wa.me/{tel_limpo}?text={quote(msg_whats)}"

    titulo_base = montar_titulo_produto_limpo(nome, ano, local_curto)
    titulo_seo = f"{titulo_base} - R$ {preco_int} | AgroGiro"
    html_box_desc, desc_meta, desc_schema = montar_textos_equipamento(
        maquina, nome, marca, ano, horas, local_curto, preco_fmt
    )

    schema_obj = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Product",
                "name": nome,
                "image": imagens_abs,
                "description": desc_schema,
                "sku": f"AGROGIRO-{maquina['id']}",
                "mpn": f"AGROGIRO-{maquina['id']}",
                "brand": {"@type": "Brand", "name": marca},
                "category": f"Máquinas Agrícolas Usadas > {tipo}",
                "productionDate": ano,
                "url": url_canonica,
                "offers": {
                    "@type": "Offer",
                    "url": url_canonica,
                    "priceCurrency": "BRL",
                    "price": f"{preco_num:.2f}",
                    "itemCondition": "https://schema.org/UsedCondition",
                    "availability": "https://schema.org/InStock",
                    "availableAtOrFrom": montar_origem_schema(local_completo),
                    "areaServed": {"@type": "Country", "name": "Brasil"},
                    "shippingDetails": {
                        "@type": "OfferShippingDetails",
                        "doesNotShip": True,
                        "shippingDestination": {
                            "@type": "DefinedRegion",
                            "addressCountry": "BR",
                        },
                    },
                    "hasMerchantReturnPolicy": {
                        "@type": "MerchantReturnPolicy",
                        "applicableCountry": "BR",
                        "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
                        "merchantReturnDays": 7,
                        "returnMethod": "https://schema.org/ReturnInStore",
                        "returnFees": "https://schema.org/ReturnFeesCustomerResponsibility",
                        "merchantReturnLink": f"{SITE_URL}/politica.html",
                    },
                    "seller": {
                        "@type": "Organization",
                        "name": "AgroGiro Máquinas Agrícolas Usadas",
                        "url": f"{SITE_URL}/",
                    },
                },
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": 1,
                        "name": "Máquinas Agrícolas Usadas",
                        "item": f"{SITE_URL}/",
                    },
                    {
                        "@type": "ListItem",
                        "position": 2,
                        "name": tipo,
                        "item": f"{SITE_URL}/#maquinas",
                    },
                    {
                        "@type": "ListItem",
                        "position": 3,
                        "name": nome,
                        "item": url_canonica,
                    },
                ],
            },
        ],
    }
    schema_json = json.dumps(schema_obj, ensure_ascii=False, indent=2)

    thumbs_html = "\n".join(
        f'<img src="{html.escape(src)}" alt="{html.escape(nome)} - foto {idx + 1}" '
        f'class="thumb{" ativo" if idx == 0 else ""}" id="thumb-{idx}" '
        f'onclick="mudarImagem({idx})" loading="lazy" decoding="async">'
        for idx, src in enumerate(imagens_rel)
    )

    botoes_galeria = ""
    if len(imagens_rel) > 1:
        botoes_galeria = (
            '<button class="galeria-btn prev" onclick="navegarGaleria(-1)" aria-label="Foto anterior">'
            '<i class="fas fa-chevron-left"></i></button>\n'
            '<button class="galeria-btn next" onclick="navegarGaleria(1)" aria-label="Próxima foto">'
            '<i class="fas fa-chevron-right"></i></button>'
        )

    cards_rel_html = ""
    if relacionadas:
        itens_rel = []
        for rm, rslug in relacionadas:
            rnome = str(rm.get("nome") or "").strip()
            rimg = url_imagem_relativa_subpasta(extrair_imagens(rm)[0])
            rpreco = formatar_preco_inteiro(rm.get("preco") or 0)
            rlocal = regiao_curta(rm.get("local") or "Brasil")
            rano = str(rm.get("ano") or "")
            itens_rel.append(
                f"""<a href="{html.escape(rslug)}" class="rel-card">
                    <div class="rel-img"><img src="{html.escape(rimg)}" alt="{html.escape(rnome)}" loading="lazy" decoding="async"></div>
                    <div class="rel-info">
                        <h3>{html.escape(rnome)}</h3>
                        <p class="rel-meta">{html.escape(rano)} • {html.escape(rlocal)}</p>
                        <p class="rel-preco">R$ {rpreco}</p>
                    </div>
                </a>"""
            )
        cards_rel_html = f"""
    <section class="container relacionadas">
        <h2>Outras máquinas disponíveis na AgroGiro</h2>
        <div class="rel-grid">
            {"".join(itens_rel)}
        </div>
    </section>"""

    return f"""<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
    <meta name="theme-color" content="#1b4332">
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">

    <!-- Google tag (gtag.js) -->
    <script async src="https://www.googletagmanager.com/gtag/js?id=AW-17745500934"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){{dataLayer.push(arguments);}}
      gtag('js', new Date());
      gtag('config', 'AW-17745500934');
    </script>
    <script>
    function gtag_report_conversion(url) {{
      var callback = function () {{
        if (typeof(url) != 'undefined') {{
          window.location = url;
        }}
      }};
      gtag('event', 'conversion', {{
          'send_to': 'AW-17745500934/Lmn2CKz_9cobEIa2241C',
          'value': 1.0,
          'currency': 'BRL',
          'transaction_id': '',
          'event_callback': callback
      }});
      return false;
    }}
    </script>

    <title>{html.escape(titulo_seo)}</title>
    <meta name="description" content="{html.escape(desc_meta)}">
    <link rel="canonical" href="{html.escape(url_canonica)}">
    <link rel="alternate" hreflang="pt-BR" href="{html.escape(url_canonica)}">
    <link rel="icon" href="../imagens/logo.png.png">

    <!-- OPEN GRAPH -->
    <meta property="og:type" content="product">
    <meta property="og:locale" content="pt_BR">
    <meta property="og:site_name" content="AgroGiro Máquinas Agrícolas Usadas">
    <meta property="og:title" content="{html.escape(titulo_seo)}">
    <meta property="og:description" content="{html.escape(desc_meta)}">
    <meta property="og:url" content="{html.escape(url_canonica)}">
    <meta property="og:image" content="{html.escape(img_principal_abs)}">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{html.escape(titulo_seo)}">
    <meta name="twitter:description" content="{html.escape(desc_meta)}">
    <meta name="twitter:image" content="{html.escape(img_principal_abs)}">

    <script type="application/ld+json">
{schema_json}
    </script>

    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0-beta3/css/all.min.css">
    <style>
        :root {{
            --green: #2d6a4f;
            --green-dark: #1b4332;
            --green-light: #e9f5ef;
            --gold: #d4a017;
            --gold-dark: #b88a12;
            --whatsapp: #25D366;
            --whatsapp-dark: #1ebe5b;
            --text: #1f2937;
            --muted: #6b7280;
            --bg: #f8faf9;
            --white: #fff;
            --shadow: 0 4px 24px rgba(0,0,0,0.08);
            --radius: 16px;
            --transition: 0.25s ease;
        }}
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: 'Segoe UI', system-ui, -apple-system, BlinkMacSystemFont, sans-serif;
            color: var(--text);
            background: var(--bg);
            line-height: 1.6;
        }}
        a {{ text-decoration: none; color: inherit; }}
        img {{ display: block; max-width: 100%; height: auto; }}
        .container {{ width: 100%; max-width: 1200px; margin: 0 auto; padding: 0 20px; }}

        .top-bar {{ background: var(--green-dark); color: rgba(255,255,255,0.9); font-size: 0.82rem; padding: 8px 0; }}
        .top-bar .container {{ display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px; }}

        header {{ background: var(--white); box-shadow: 0 1px 0 rgba(0,0,0,0.06); position: sticky; top: 0; z-index: 100; }}
        .header-inner {{ display: flex; justify-content: space-between; align-items: center; gap: 12px; padding: 10px 0; }}
        .logo {{ display: flex; align-items: center; gap: 12px; }}
        .logo-icon {{ width: 44px; height: 44px; background: linear-gradient(135deg, var(--green), var(--green-dark)); border-radius: 10px; display: flex; align-items: center; justify-content: center; color: #fff; font-size: 1.3rem; flex-shrink: 0; }}
        .logo-title {{ font-size: 1.4rem; color: var(--green-dark); font-weight: 700; line-height: 1.05; display: block; }}
        .logo small {{ font-size: 0.75rem; color: var(--muted); font-weight: 500; display: block; }}
        .btn-voltar {{ color: var(--green-dark); font-weight: 600; display: inline-flex; align-items: center; gap: 6px; font-size: 0.92rem; padding: 8px 14px; border-radius: 50px; background: var(--green-light); transition: var(--transition); }}
        .btn-voltar:hover {{ background: var(--green); color: #fff; }}

        .breadcrumb {{ padding: 18px 0 0; font-size: 0.85rem; color: var(--muted); display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }}
        .breadcrumb a:hover {{ color: var(--green-dark); text-decoration: underline; }}

        .produto-container {{ display: flex; flex-wrap: wrap; gap: 40px; padding: 24px 0 56px; align-items: flex-start; }}
        .col-galeria {{ flex: 1.5; min-width: 0; width: 100%; }}
        .col-detalhes {{ flex: 1; min-width: 0; width: 100%; position: sticky; top: 88px; }}

        .galeria-principal {{ width: 100%; aspect-ratio: 4 / 3; background: #eef2f0; border-radius: 12px; margin-bottom: 16px; display: flex; align-items: center; justify-content: center; overflow: hidden; border: 1px solid #e5e7eb; position: relative; }}
        .galeria-principal img {{ width: 100%; height: 100%; object-fit: contain; padding: 10px; }}
        .galeria-btn {{ position: absolute; top: 50%; transform: translateY(-50%); width: 44px; height: 44px; border: none; border-radius: 50%; background: rgba(255,255,255,0.92); color: var(--green-dark); cursor: pointer; display: flex; align-items: center; justify-content: center; font-size: 1.1rem; box-shadow: 0 2px 8px rgba(0,0,0,0.15); transition: 0.2s; z-index: 2; }}
        .galeria-btn:hover {{ background: #fff; transform: translateY(-50%) scale(1.05); }}
        .galeria-btn.prev {{ left: 10px; }}
        .galeria-btn.next {{ right: 10px; }}

        .galeria-thumbs {{ display: flex; gap: 12px; overflow-x: auto; padding-bottom: 10px; }}
        .thumb {{ flex: 0 0 90px; height: 70px; background: #fff; border-radius: 8px; cursor: pointer; object-fit: contain; opacity: 0.55; transition: 0.2s; border: 2px solid #e5e7eb; padding: 4px; }}
        .thumb:hover, .thumb.ativo {{ opacity: 1; border-color: var(--green); }}

        .badge-tipo {{ display: inline-block; background: var(--green-light); color: var(--green-dark); font-size: 0.78rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em; padding: 4px 12px; border-radius: 50px; margin-bottom: 10px; }}
        .detalhes-header h1 {{ font-size: clamp(1.4rem, 3vw, 2.1rem); color: var(--green-dark); margin-bottom: 10px; line-height: 1.25; }}
        .preco-box {{ font-size: clamp(1.8rem, 4vw, 2.4rem); font-weight: 800; color: var(--gold); margin-bottom: 20px; }}

        .especificacoes {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; margin-bottom: 24px; }}
        .espec {{ background: var(--white); padding: 14px 16px; border-radius: 10px; border: 1px solid #e5e7eb; }}
        .espec small {{ display: block; color: var(--muted); font-size: 0.74rem; text-transform: uppercase; font-weight: 600; letter-spacing: 0.5px; margin-bottom: 4px; }}
        .espec strong {{ font-size: 1.02rem; color: var(--text); word-break: break-word; }}

        .descricao-box {{ background: var(--white); padding: 18px 20px; border-radius: 12px; border: 1px solid #e5e7eb; margin-bottom: 24px; font-size: 0.94rem; color: #374151; }}
        .descricao-box h2 {{ font-size: 1rem; color: var(--green-dark); margin-bottom: 8px; }}
        .descricao-box p + p {{ margin-top: 10px; }}

        .contato-box {{ background: var(--white); padding: 24px; border-radius: 12px; border: 1px solid #e5e7eb; box-shadow: var(--shadow); }}
        .contato-box h2 {{ margin-bottom: 14px; color: var(--green-dark); font-size: 1.1rem; text-align: center; }}
        .btn-whats {{ display: flex; justify-content: center; align-items: center; gap: 10px; width: 100%; background: var(--whatsapp); color: #fff; padding: 15px; border-radius: 10px; font-size: 1.05rem; font-weight: 700; margin-bottom: 18px; transition: 0.2s; text-align: center; }}
        .btn-whats:hover {{ background: var(--whatsapp-dark); transform: translateY(-2px); }}
        .vendedor-info {{ display: flex; flex-direction: column; gap: 10px; color: #4b5563; font-size: 0.94rem; background: #f9fafb; padding: 14px; border-radius: 8px; border: 1px solid #f3f4f6; }}
        .vendedor-info p {{ display: flex; align-items: center; gap: 10px; }}
        .vendedor-info i {{ color: var(--green); width: 18px; text-align: center; }}

        .relacionadas {{ padding: 16px 20px 64px; }}
        .relacionadas h2 {{ font-size: 1.4rem; color: var(--green-dark); margin-bottom: 20px; }}
        .rel-grid {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px; }}
        .rel-card {{ background: var(--white); border-radius: var(--radius); overflow: hidden; border: 1px solid #e5e7eb; box-shadow: var(--shadow); transition: var(--transition); display: flex; flex-direction: column; }}
        .rel-card:hover {{ transform: translateY(-3px); }}
        .rel-img {{ height: 190px; background: #f4f4f4; display: flex; align-items: center; justify-content: center; }}
        .rel-img img {{ width: 100%; height: 100%; object-fit: contain; }}
        .rel-info {{ padding: 16px; display: flex; flex-direction: column; flex: 1; }}
        .rel-info h3 {{ font-size: 0.98rem; color: var(--green-dark); margin-bottom: 6px; line-height: 1.3; }}
        .rel-meta {{ font-size: 0.82rem; color: var(--muted); margin-bottom: 10px; }}
        .rel-preco {{ font-size: 1.25rem; font-weight: 800; color: var(--gold); margin-top: auto; }}

        footer {{ background: var(--green-dark); color: rgba(255,255,255,0.85); padding: 40px 0 20px; font-size: 0.9rem; }}
        .footer-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 30px; margin-bottom: 30px; }}
        footer h4 {{ color: #fff; margin-bottom: 12px; }}
        footer ul {{ list-style: none; }}
        footer ul li {{ margin-bottom: 8px; }}
        footer ul li a:hover {{ color: #fde68a; text-decoration: underline; }}
        .footer-socials {{ display: flex; justify-content: center; gap: 12px; margin-bottom: 16px; }}
        .footer-social-btn {{ width: 42px; height: 42px; border-radius: 50%; background: rgba(255,255,255,0.12); border: 1px solid rgba(255,255,255,0.2); color: #fff; display: inline-flex; align-items: center; justify-content: center; font-size: 1.1rem; transition: var(--transition); }}
        .footer-social-btn:hover {{ background: var(--gold); border-color: var(--gold); transform: translateY(-2px); }}

        @media (max-width: 900px) {{
            .produto-container {{ flex-direction: column; gap: 24px; }}
            .col-detalhes {{ position: static; }}
            .rel-grid {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
        }}
        @media (max-width: 640px) {{
            .top-bar {{ display: none; }}
            .rel-grid {{ grid-template-columns: 1fr; }}
            .especificacoes {{ grid-template-columns: 1fr; }}
        }}
    </style>
</head>
<body>
    <div class="top-bar">
        <div class="container">
            <span><i class="fas fa-shield-alt"></i> Máquinas Usadas com procedência verificada</span>
            <span><i class="fab fa-whatsapp"></i> Resposta em até 30 minutos</span>
        </div>
    </div>

    <header>
        <div class="container header-inner">
            <a href="../" class="logo">
                <div class="logo-icon"><i class="fas fa-tractor"></i></div>
                <div>
                    <span class="logo-title">AgroGiro</span>
                    <small>Máquinas agrícolas de confiança</small>
                </div>
            </a>
            <a href="../" class="btn-voltar"><i class="fas fa-arrow-left"></i> Voltar ao Catálogo</a>
        </div>
    </header>

    <nav class="container breadcrumb" aria-label="Navegação">
        <a href="../">Início</a>
        <span>/</span>
        <a href="../#maquinas">{html.escape(tipo)}</a>
        <span>/</span>
        <span>{html.escape(nome)}</span>
    </nav>

    <main class="container produto-container">
        <div class="col-galeria">
            <div class="galeria-principal">
                {botoes_galeria}
                <img src="{html.escape(imagens_rel[0])}" id="imgPrincipal" alt="{html.escape(nome)} usado à venda em {html.escape(local_curto)} - AgroGiro">
            </div>
            <div class="galeria-thumbs" id="thumbsContainer">
                {thumbs_html}
            </div>
        </div>

        <div class="col-detalhes">
            <div class="detalhes-header">
                <span class="badge-tipo">{html.escape(tipo)} • Usado</span>
                <h1>{html.escape(nome)}</h1>
                <div class="preco-box">{html.escape(preco_fmt)}</div>
            </div>

            <div class="especificacoes">
                <div class="espec"><small>Marca</small><strong>{html.escape(marca)}</strong></div>
                <div class="espec"><small>Ano</small><strong>{html.escape(ano)}</strong></div>
                <div class="espec"><small>Horas / Estado</small><strong>{html.escape(horas_txt)}</strong></div>
                <div class="espec"><small>Local / Região</small><strong>{html.escape(local_curto)}</strong></div>
            </div>

            <div class="descricao-box">
                <h2>Informações do equipamento</h2>
                {html_box_desc}
            </div>

            <div class="contato-box">
                <h2>Gostou desta máquina?</h2>
                <a href="{html.escape(link_whats)}" class="btn-whats" target="_blank" rel="noopener" onclick="return gtag_report_conversion('{html.escape(link_whats)}');">
                    <i class="fab fa-whatsapp"></i> Falar sobre esta máquina no WhatsApp
                </a>
                <div class="vendedor-info">
                    <p><i class="fas fa-phone-alt"></i> {html.escape(tel_vendedor)}</p>
                    <p><i class="fas fa-envelope"></i> {html.escape(email_vendedor)}</p>
                    <p><i class="fas fa-map-marker-alt"></i> {html.escape(local_completo)}</p>
                </div>
            </div>
        </div>
    </main>
    {cards_rel_html}

    <footer>
        <div class="container">
            <div class="footer-grid">
                <div>
                    <h4>AgroGiro</h4>
                    <p>Sua plataforma de máquinas agrícolas com foco em transparência, procedência verificada e atendimento humano pelo WhatsApp.</p>
                </div>
                <div>
                    <h4>Contato</h4>
                    <ul>
                        <li><i class="fab fa-whatsapp"></i> (16) 99785-4876</li>
                        <li><i class="fas fa-envelope"></i> contato.agrogiro@gmail.com</li>
                        <li><i class="fas fa-clock"></i> Seg–Sext, 8h às 17h</li>
                        <li><i class="fas fa-clock"></i> Sáb, 8h às 13h</li>
                    </ul>
                </div>
                <div>
                    <h4>Equipamentos</h4>
                    <ul>
                        <li><a href="../tratores-usados.html">Tratores Usados</a></li>
                        <li><a href="../tratores-massey-ferguson.html">Tratores Massey Ferguson</a></li>
                        <li><a href="../tratores-valtra.html">Tratores Valtra</a></li>
                        <li><a href="../colheitadeiras-usadas.html">Colheitadeiras Usadas</a></li>
                        <li><a href="../plantadeiras-usadas.html">Plantadeiras Usadas</a></li>
                        <li><a href="../pulverizadores-jacto.html">Pulverizadores Jacto</a></li>
                        <li><a href="../implementos-tatu-marchesan.html">Implementos Tatu Marchesan</a></li>
                        <li><a href="../implementos-usados.html">Implementos Agrícolas Usados</a></li>
                    </ul>
                </div>
            </div>
            <div style="border-top: 1px solid rgba(255,255,255,0.1); padding-top: 20px; text-align: center;">
                <div class="footer-socials">
                    <a href="https://www.instagram.com/agrogiro_maquinasagricolas/" class="footer-social-btn" target="_blank" rel="noopener" aria-label="Instagram AgroGiro"><i class="fab fa-instagram"></i></a>
                    <a href="https://www.facebook.com/profile.php?id=61591246567362" class="footer-social-btn" target="_blank" rel="noopener" aria-label="Facebook AgroGiro"><i class="fab fa-facebook-f"></i></a>
                    <a href="https://www.youtube.com/@AgroGiroM%C3%A1quinasAgr%C3%ADcolas" class="footer-social-btn" target="_blank" rel="noopener" aria-label="YouTube AgroGiro"><i class="fab fa-youtube"></i></a>
                </div>
                <p style="margin-bottom: 8px;"><a href="../politica.html" style="color: rgba(255,255,255,0.85); text-decoration: underline;">Política de Intermediação e Condições de Venda</a></p>
                <p>© <span id="ano"></span> AgroGiro. Todos os direitos reservados.</p>
            </div>
        </div>
    </footer>

    <script>
        var imagensGaleria = {json.dumps(imagens_rel, ensure_ascii=False)};
        var imagemAtualIndex = 0;

        function mudarImagem(index) {{
            if (index < 0 || index >= imagensGaleria.length) return;
            imagemAtualIndex = index;
            var imgPrincipal = document.getElementById('imgPrincipal');
            if (imgPrincipal) {{
                imgPrincipal.src = imagensGaleria[index];
                document.querySelectorAll('.thumb').forEach(function(t) {{ t.classList.remove('ativo'); }});
                var thumbAtivo = document.getElementById('thumb-' + index);
                if (thumbAtivo) {{
                    thumbAtivo.classList.add('ativo');
                    thumbAtivo.scrollIntoView({{ behavior: 'smooth', block: 'nearest', inline: 'center' }});
                }}
            }}
        }}

        function navegarGaleria(direcao) {{
            var novo = imagemAtualIndex + direcao;
            if (novo >= imagensGaleria.length) novo = 0;
            if (novo < 0) novo = imagensGaleria.length - 1;
            mudarImagem(novo);
        }}

        document.getElementById('ano').textContent = new Date().getFullYear();
    </script>
</body>
</html>
"""


# ==============================================================================
# 3. SITEMAP.XML + FEED.XML + ATUALIZAÇÃO DO NOSCRIPT DO INDEX.HTML
# ==============================================================================
def gerar_sitemap(maquinas_com_slug: list[tuple[dict, str]]):
    hoje = datetime.now().strftime("%Y-%m-%d")
    urls = [
        (f"{SITE_URL}/", "1.0"),
    ]

    ignorados = {"index.html", "404.html", "links.html"}
    paginas_raiz = []
    for nome_arq in PAGINAS_CATEGORIA_ORDEM:
        if (BASE_DIR / nome_arq).exists():
            paginas_raiz.append(nome_arq)

    for arq in sorted(BASE_DIR.glob("*.html")):
        nome = arq.name
        if nome in ignorados or nome in paginas_raiz or nome.startswith("google"):
            continue
        paginas_raiz.append(nome)

    for nome_arq in paginas_raiz:
        prio = "0.4" if nome_arq == "politica.html" else "0.8"
        urls.append((f"{SITE_URL}/{nome_arq}", prio))

    for _, slug in maquinas_com_slug:
        urls.append((f"{SITE_URL}/maquinas/{slug}", "0.9"))

    linhas = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for loc, prio in urls:
        linhas.append("  <url>")
        linhas.append(f"    <loc>{xml_escape(loc)}</loc>")
        linhas.append(f"    <lastmod>{hoje}</lastmod>")
        linhas.append(f"    <priority>{prio}</priority>")
        linhas.append("  </url>")
    linhas.append("</urlset>")

    ARQUIVO_SITEMAP.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print(f"[OK] sitemap.xml gerado com {len(urls)} URLs reais (zero ?id=).")


def gerar_feed_xml(maquinas_com_slug: list[tuple[dict, str]]):
    linhas = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<rss xmlns:g="http://base.google.com/ns/1.0" version="2.0">',
        "  <channel>",
        "    <title>AgroGiro Máquinas Agrícolas Usadas</title>",
        f"    <link>{SITE_URL}/</link>",
        "    <description>Máquinas agrícolas usadas à venda em todo o Brasil com preço real: tratores, colheitadeiras, plantadeiras, pulverizadores e implementos. Negocie direto no WhatsApp.</description>",
        "",
    ]

    for m, slug in maquinas_com_slug:
        nome = str(m.get("nome") or "Máquina Agrícola").strip()
        marca = normalizar_marca(m.get("marca"))
        tipo = str(m.get("tipo") or "Implementos").strip()
        ano = str(m.get("ano") or "Consulte").strip()
        horas = m.get("horas")
        local_completo = str(m.get("local") or "Brasil").strip()
        local_curto = regiao_curta(local_completo)
        preco_num = float(m.get("preco") or 0)
        preco_fmt = formatar_preco_centavos(preco_num)
        link = f"{SITE_URL}/maquinas/{slug}"

        imgs_abs = [url_imagem_absoluta(i) for i in extrair_imagens(m)]
        img_principal = imgs_abs[0]
        imgs_extras = imgs_abs[1:10]

        titulo_feed = montar_titulo_produto_limpo(nome, ano, local_curto)[:150]
        _, _, desc_feed = montar_textos_equipamento(
            m, nome, marca, ano, horas, local_curto, preco_fmt
        )

        linhas.append("    <item>")
        linhas.append(f"      <g:id>AGROGIRO-{m['id']}</g:id>")
        linhas.append(f"      <g:title>{xml_escape(titulo_feed)}</g:title>")
        linhas.append(f"      <g:description>{xml_escape(desc_feed)}</g:description>")
        linhas.append(f"      <g:link>{xml_escape(link)}</g:link>")
        linhas.append(f"      <g:image_link>{xml_escape(img_principal)}</g:image_link>")
        for extra in imgs_extras:
            linhas.append(
                f"      <g:additional_image_link>{xml_escape(extra)}</g:additional_image_link>"
            )
        linhas.append("      <g:availability>in_stock</g:availability>")
        linhas.append(f"      <g:price>{preco_num:.2f} BRL</g:price>")
        linhas.append("      <g:condition>used</g:condition>")
        linhas.append(f"      <g:brand>{xml_escape(marca)}</g:brand>")
        linhas.append("      <g:identifier_exists>false</g:identifier_exists>")
        linhas.append("      <g:google_product_category>112</g:google_product_category>")
        linhas.append(
            f"      <g:product_type>{xml_escape(f'Máquinas Agrícolas Usadas > {tipo}')}</g:product_type>"
        )
        linhas.append("      <g:shipping>")
        linhas.append("        <g:country>BR</g:country>")
        linhas.append("        <g:service>Retirada no local / Frete a combinar</g:service>")
        linhas.append("        <g:price>0.00 BRL</g:price>")
        linhas.append("      </g:shipping>")
        linhas.append("    </item>")

    linhas.append("")
    linhas.append("  </channel>")
    linhas.append("</rss>")

    ARQUIVO_FEED_XML.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print(f"[OK] feed.xml atualizado com {len(maquinas_com_slug)} máquinas (links HTML reais).")


def atualizar_noscript_index(maquinas_com_slug: list[tuple[dict, str]]):
    if not ARQUIVO_INDEX.exists():
        return

    conteudo = ARQUIVO_INDEX.read_text(encoding="utf-8")
    marcador_ini = "<!-- INICIO_NOSCRIPT_MAQUINAS -->"
    marcador_fim = "<!-- FIM_NOSCRIPT_MAQUINAS -->"
    if marcador_ini not in conteudo or marcador_fim not in conteudo:
        print("[AVISO] Marcadores do <noscript> não encontrados no index.html (pulando atualização).")
        return

    itens = []
    for m, slug in maquinas_com_slug:
        nome = str(m.get("nome") or "").strip()
        ano = str(m.get("ano") or "")
        local_curto = regiao_curta(m.get("local") or "Brasil")
        preco = formatar_preco_inteiro(m.get("preco") or 0)
        itens.append(
            f'                <li><a href="maquinas/{html.escape(slug)}">'
            f"{html.escape(nome)} - {html.escape(ano)} - {html.escape(local_curto)} - R$ {preco}</a></li>"
        )

    bloco_novo = (
        f"{marcador_ini}\n"
        "        <noscript>\n"
        "            <ul>\n"
        + "\n".join(itens)
        + "\n            </ul>\n"
        "        </noscript>\n"
        f"        {marcador_fim}"
    )

    novo_conteudo = re.sub(
        rf"{re.escape(marcador_ini)}.*?{re.escape(marcador_fim)}",
        bloco_novo,
        conteudo,
        flags=re.DOTALL,
    )
    ARQUIVO_INDEX.write_text(novo_conteudo, encoding="utf-8")
    print(f"[OK] <noscript> do index.html sincronizado com {len(maquinas_com_slug)} links HTML reais.")


# ==============================================================================
# 4. EXECUÇÃO PRINCIPAL
# ==============================================================================
def main():
    maquinas = ler_catalogo_js(ARQUIVO_MAQUINAS)
    PASTA_MAQUINAS.mkdir(exist_ok=True)

    maquinas_com_slug = [(m, gerar_slug_maquina(m)) for m in maquinas]
    slugs_ativos = {slug for _, slug in maquinas_com_slug}

    removidas = 0
    for antigo in PASTA_MAQUINAS.glob("*.html"):
        if antigo.name not in slugs_ativos:
            antigo.unlink()
            removidas += 1

    for m, slug in maquinas_com_slug:
        mesmo_tipo = [
            (om, oslug)
            for om, oslug in maquinas_com_slug
            if om["id"] != m["id"] and om.get("tipo") == m.get("tipo")
        ]
        outras = [
            (om, oslug)
            for om, oslug in maquinas_com_slug
            if om["id"] != m["id"] and om.get("tipo") != m.get("tipo")
        ]
        relacionadas = (mesmo_tipo + outras)[:3]

        html_final = montar_html_maquina(m, slug, relacionadas)
        (PASTA_MAQUINAS / slug).write_text(html_final, encoding="utf-8")

    print("=" * 60)
    print(f"[OK] {len(maquinas_com_slug)} páginas HTML individuais geradas em: {PASTA_MAQUINAS}")
    if removidas:
        print(f"[OK] {removidas} página(s) antiga(s) de máquinas vendidas removida(s).")

    gerar_sitemap(maquinas_com_slug)
    gerar_feed_xml(maquinas_com_slug)
    atualizar_noscript_index(maquinas_com_slug)
    print("=" * 60)
    print("PRONTO! Suba no GitHub: index.html, sitemap.xml, feed.xml e a pasta maquinas/.")


if __name__ == "__main__":
    main()
