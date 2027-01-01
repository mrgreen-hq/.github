"""Comprobación local de la portada de GitHub, sin red ni dependencias externas."""
from hashlib import sha256
from html import unescape
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PAGES = ("README.md", "profile/README.md", "profile/README.en.md")
LOGO = "f65befc8ed258556636e85afa8b960f45d365d4f830c2250d168dd60ead999ec"
AVATAR = "45e8a061ed3c6ced4ae4c596faf91336ca4bdb0f355e1ebefbd62a91926e3acd"
LINK = re.compile(r"""(?: \]\(\s* | \b(?:href|src|srcset)\s*=\s*["']? |
                         ^\s*\[[^\]]+\]:\s* | (?=https?://) ) ([^\s)"'<>]+)""", re.I | re.M | re.X)


def local(root, path):
    if not path.resolve().is_relative_to(root) or path.is_symlink() or not path.is_file() or not path.stat().st_size:
        raise ValueError(f"archivo ausente, vacío o fuera del repositorio ({path.name})")
    return path


def check_link(root, page, link):
    url = urlsplit(link)
    path = unquote(url.path)
    if url.scheme == "mailto" and not url.netloc and path == "hello@mrgreen.sh":
        return
    if not url.scheme and not url.netloc and not path.startswith("/"):
        local(root, page.parent / path if path else page)
        return
    host = url.netloc.lower()
    if url.scheme == "https" and re.fullmatch(r"(?:[a-z0-9-]+\.)*mrgreen\.sh", host):
        return
    if url.scheme == "https" and host in ("github.com", "raw.githubusercontent.com"):
        parts = path.strip("/").split("/")
        if host == "github.com" and parts == ["mrgreen-hq"]:
            return
        if (len(parts) >= 2 and parts[0] == "mrgreen-hq" and parts[1] in (".github", "bloodcode")
                and not {"", ".", ".."}.intersection(parts) and "\\" not in path):
            # La vista de la organización necesita URLs absolutas para sus imágenes.
            prefix = ["blob", "main"] if host == "github.com" else ["main"]
            if parts[1] == ".github" and parts[2:2 + len(prefix)] == prefix:
                local(root, root.joinpath(*parts[2 + len(prefix):]))
            return
    raise ValueError("destino fuera de los proyectos y dominios públicos de MrGreen")


def check(root=ROOT):
    root = root.resolve()
    assets = root / "profile/assets"
    if sha256(local(root, assets / "mrgreen.svg").read_bytes()).hexdigest() != LOGO:
        raise ValueError("profile/assets/mrgreen.svg debe coincidir con el original de marca")
    # Esta huella identifica la exportación transparente de 1024 × 1024.
    if sha256(local(root, assets / "mrgreen-avatar.png").read_bytes()).hexdigest() != AVATAR:
        raise ValueError("profile/assets/mrgreen-avatar.png debe coincidir con la exportación aprobada")
    count = 0
    for name in PAGES:
        page = local(root, root / name)
        text = page.read_text(encoding="utf-8")
        for match in LINK.finditer(text):
            try:
                check_link(root, page, unescape(match[1]))
            except ValueError as error:
                line = text.count("\n", 0, match.start()) + 1
                raise ValueError(f"{name}, línea {line} — {error}") from None
            count += 1
    return count


if __name__ == "__main__":
    try:
        print(f"Perfil verificado · {len(PAGES)} páginas · {check()} enlaces e imágenes")
    except (OSError, ValueError) as problem:
        raise SystemExit(str(problem))
