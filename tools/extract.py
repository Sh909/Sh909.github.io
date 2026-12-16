"""Saca nombre, subtítulo, texto promocional, palabras clave y descripción de Studiario e IMG Medidas
(fichas de la App Store) a tools/apps.json. Solo hace falta volver a ejecutarlo si cambian las fichas."""
import json, re, sys
from pathlib import Path
here = Path(__file__).parent
studiario = Path("/Users/angelf/Documents/Studiario/Tools/appstore/metadata")
img = Path("/Users/angelf/Downloads/Img measures imagenes/IMG Apple/fichas-appstore-todos-los-idiomas.txt")
out = {"studiario": {}, "img": {}}
for p in sorted(studiario.glob("*.json")):
    d = json.loads(p.read_text())
    out["studiario"][p.stem] = {k: d[k] for k in ("name", "subtitle", "promo", "keywords", "description")}
text = img.read_text()
for block in re.split(r"^=== ", text, flags=re.M)[1:]:
    lang = re.search(r"\((\w+)\)", block.splitlines()[0]).group(1)
    def field(name):
        m = re.search(r"^" + name + r"[^\n]*:\n(.+?)\n\n", block, flags=re.M | re.S)
        return m.group(1).strip()
    out["img"][lang] = {"name": field("NOMBRE"), "subtitle": field("SUBTÍTULO"),
                        "promo": field("TEXTO PROMOCIONAL"), "keywords": field("PALABRAS CLAVE"),
                        "description": re.search(r"^DESCRIPCIÓN[^\n]*:\n(.+)", block, flags=re.M | re.S).group(1).strip()}
(here / "apps.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
print(len(out["studiario"]), len(out["img"]))
