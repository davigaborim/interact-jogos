"""Monta a galeria do site a partir das fotos originais.

    python -I ferramentas/galeria.py ferramentas/galeria.json C:/Users/erikg/Desktop/fotos-interact-cgu

Lê o manifesto (grupos e fotos, com legenda e alt), gera duas larguras em
WebP de cada foto em site/images/galeria/ (miniatura de 900 px e a grande
de 1800 px) e reescreve a grade do site/galeria.html entre os marcadores
<!-- galeria:inicio --> e <!-- galeria:fim -->.

As fotos de celular trazem no EXIF o GPS de onde foram tiradas. Aqui só os
pixels são copiados para um arquivo novo, então nenhum metadado (local,
aparelho, data) vai para o site. A rotação do EXIF é aplicada antes.

Precisa de Pillow; HEIC do iPhone precisa também de pillow-heif.
"""

import html
import json
import sys
from pathlib import Path

from PIL import Image, ImageOps

try:
    import pillow_heif

    pillow_heif.register_heif_opener()
except ImportError:
    pass

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "site" / "images" / "galeria"
PAGINA = RAIZ / "site" / "galeria.html"
LARGURAS = {"p": 900, "g": 1800}
QUALIDADE = 80


def gerar(origem: Path, nome: str):
    with Image.open(origem) as bruta:
        foto = ImageOps.exif_transpose(bruta).convert("RGB")
    limpa = Image.new("RGB", foto.size)
    limpa.paste(foto)
    tamanhos = {}
    for sufixo, largura in LARGURAS.items():
        copia = limpa.copy()
        if copia.width > largura:
            copia = copia.resize((largura, round(copia.height * largura / copia.width)), Image.LANCZOS)
        copia.save(SAIDA / f"{nome}-{sufixo}.webp", "WEBP", quality=QUALIDADE, method=6)
        tamanhos[sufixo] = copia.size
    return tamanhos


def figura(foto, tamanhos, primeira):
    (lp, ap), (lg, ag) = tamanhos["p"], tamanhos["g"]
    nome = foto["nome"]
    alt = html.escape(foto["alt"], quote=True)
    legenda = html.escape(foto.get("legenda", ""))
    carregar = 'fetchpriority="high"' if primeira else 'loading="lazy"'
    pe = f"\n          <figcaption>{legenda}</figcaption>" if legenda else ""
    return (
        f'        <figure class="mosaico__item">\n'
        f'          <a href="images/galeria/{nome}-g.webp" data-largura="{lg}" data-altura="{ag}">\n'
        f'            <img src="images/galeria/{nome}-p.webp" width="{lp}" height="{ap}" {carregar} alt="{alt}" />\n'
        f"          </a>{pe}\n"
        f"        </figure>"
    )


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    manifesto = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    origem = Path(sys.argv[2])
    SAIDA.mkdir(parents=True, exist_ok=True)

    usados, blocos, primeira = set(), [], True
    for grupo in manifesto["grupos"]:
        figuras = []
        for foto in grupo["fotos"]:
            if foto["nome"] in usados:
                sys.exit(f"nome repetido: {foto['nome']}")
            usados.add(foto["nome"])
            tamanhos = gerar(origem / foto["de"], foto["nome"])
            figuras.append(figura(foto, tamanhos, primeira))
            primeira = False
            print(f"  {foto['nome']}: {tamanhos['g'][0]}x{tamanhos['g'][1]}")
        titulo = html.escape(grupo["titulo"])
        texto = f'\n        <p class="mosaico__texto">{html.escape(grupo["texto"])}</p>' if grupo.get("texto") else ""
        blocos.append(
            f'      <section class="mosaico" id="{grupo["id"]}" aria-labelledby="t-{grupo["id"]}">\n'
            f'        <h2 id="t-{grupo["id"]}">{titulo}</h2>{texto}\n'
            f'        <div class="mosaico__grade">\n' + "\n".join(figuras) + "\n        </div>\n      </section>"
        )

    # Apaga o que sobrou de uma rodada anterior.
    for velho in SAIDA.glob("*.webp"):
        if velho.stem.rsplit("-", 1)[0] not in usados:
            velho.unlink()

    pagina = PAGINA.read_text(encoding="utf-8")
    inicio, fim = "<!-- galeria:inicio -->", "<!-- galeria:fim -->"
    antes, resto = pagina.split(inicio, 1)
    _, depois = resto.split(fim, 1)
    PAGINA.write_text(f"{antes}{inicio}\n" + "\n\n".join(blocos) + f"\n      {fim}{depois}", encoding="utf-8")
    print(f"{len(usados)} fotos em {len(blocos)} grupos")


if __name__ == "__main__":
    main()
