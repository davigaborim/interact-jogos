"""Monta o app.zip que vai para a Hostinger, a partir da pasta (não do git).

    python -P -E ferramentas/empacotar.py

As fotos do clube não entram no GitHub (ver .gitignore), então o zip não
pode sair de `git archive HEAD`: leva o que o git conhece na pasta, com as
mudanças ainda sem commit, mais tudo de site/images/. O estado do placar,
os rascunhos e o .env ficam de fora porque o .gitignore já os ignora.
"""

import subprocess
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DESTINO = RAIZ / "app.zip"


def main():
    listados = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
        cwd=RAIZ, capture_output=True, check=True,
    ).stdout.decode("utf-8").split("\0")
    arquivos = {RAIZ / nome for nome in listados if nome}
    arquivos |= {p for p in (RAIZ / "site" / "images").rglob("*") if p.is_file()}
    # Apagado na pasta mas ainda no índice do git: não vai.
    arquivos = sorted(p for p in arquivos if p.is_file() and p != DESTINO)

    with zipfile.ZipFile(DESTINO, "w", zipfile.ZIP_DEFLATED) as zipado:
        for p in arquivos:
            zipado.write(p, p.relative_to(RAIZ).as_posix())
    fotos = sum(1 for p in arquivos if "images" in p.parts)
    print(f"app.zip: {len(arquivos)} arquivos ({fotos} imagens), {DESTINO.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
