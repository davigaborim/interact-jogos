"""Converte uma foto original para o site, sem nenhum metadado.

    python -P -E ferramentas/converter.py <origem> <destino.webp|.jpg> <largura> [altura]

Com só a largura, reduz mantendo a proporção. Com largura e altura,
recorta no centro para esse tamanho exato (é o caso do og:image, 1200x630).
Como em galeria.py, só os pixels vão para o arquivo novo: o GPS e o resto
do EXIF ficam para trás. HEIC precisa de pillow-heif.
"""

import sys
from pathlib import Path

from PIL import Image, ImageOps

try:
    import pillow_heif

    pillow_heif.register_heif_opener()
except ImportError:
    pass


def main():
    if len(sys.argv) not in (4, 5):
        sys.exit(__doc__)
    origem, destino, largura = Path(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3])
    with Image.open(origem) as bruta:
        foto = ImageOps.exif_transpose(bruta).convert("RGB")
    limpa = Image.new("RGB", foto.size)
    limpa.paste(foto)
    if len(sys.argv) == 5:
        limpa = ImageOps.fit(limpa, (largura, int(sys.argv[4])), Image.LANCZOS)
    elif limpa.width > largura:
        limpa = limpa.resize((largura, round(limpa.height * largura / limpa.width)), Image.LANCZOS)
    if destino.suffix.lower() == ".webp":
        limpa.save(destino, "WEBP", quality=80, method=6)
    else:
        limpa.save(destino, "JPEG", quality=82, optimize=True, progressive=True)
    print(f"{destino.name}: {limpa.width}x{limpa.height}, {destino.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
