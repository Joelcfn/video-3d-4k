"""Inicia um projeto independente. Python 3.9+ e biblioteca padrão."""
import argparse
import json
import re
import unicodedata
from fractions import Fraction
from pathlib import Path


def positivo(s):
    try:
        x = Fraction(s.replace(",", "."))
    except (ValueError, ZeroDivisionError) as err:
        raise argparse.ArgumentTypeError("Número inválido") from err
    if x <= 0:
        raise argparse.ArgumentTypeError("Usa um número positivo")
    return x


def iniciar():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("raiz", type=Path)
    p.add_argument("nome")
    p.add_argument("--duracao", type=positivo, default=Fraction(15))
    p.add_argument("--fps", type=positivo, default=Fraction(60))
    p.add_argument("--formato", choices=("horizontal", "vertical", "quadrado"), default="horizontal")
    p.add_argument("--som", choices=("silencio", "musica", "efeitos", "mistura", "voz"), default="silencio")
    p.add_argument("--loop", action=argparse.BooleanOptionalAction, default=True)
    opt = p.parse_args()
    nome = " ".join(opt.nome.split())
    if not nome:
        p.error("Falta o nome do vídeo.")
    chave = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode()
    chave = re.sub("[^a-z0-9]+", "-", chave.lower()).strip("-")[:54].rstrip("-") or "animacao"
    raiz = opt.raiz.expanduser().resolve()
    pac = Path(__file__).resolve().parents[1]
    if raiz == pac or pac in raiz.parents:
        p.error("Escolhe uma pasta de projetos fora da skill.")
    total = int(opt.duracao * opt.fps + Fraction(1, 2))
    if total < 1:
        p.error("Duração inferior a um fotograma.")
    tam = {"horizontal": (3840, 2160), "vertical": (2160, 3840), "quadrado": (3840, 3840)}[opt.formato]
    raiz.mkdir(parents=True, exist_ok=True)
    for i in range(1, 10001):
        pasta = raiz / ("video-" + chave + ("" if i == 1 else f"-{i:02}"))
        try:
            pasta.mkdir()
            break
        except FileExistsError:
            continue
    else:
        p.error("Escolhe outro nome.")
    for sub in ("referencias", "blender", "scripts", "provas", "quadros", "som", "entrega"):
        (pasta / sub).mkdir()
    cfg = dict(nome=nome, formato=opt.formato, largura=tam[0], altura=tam[1],
               duracao_pedida=str(opt.duracao), fps=str(opt.fps), quadros=total,
               duracao_real=str(total / opt.fps), loop=opt.loop, som=opt.som)
    (pasta / "video.json").write_text(json.dumps(cfg, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
    info = (f"{tam[0]} × {tam[1]} · {opt.fps} fps · {total} fotogramas · "
            f"{float(total / opt.fps):.4f} s · {opt.som} · " + ("loop" if opt.loop else "sem loop"))
    estado = (f"# {nome}\n\n{info}\n\n## Etapa\n\nPreparação. Ainda sem provas ou aprovações.\n\n"
              "## Referências e decisões\n\nDistinguir observações, escolhas e estimativas.\n\n"
              "## Próxima ação\n\nRegistar o pedido e completar o plano com o que já é conhecido.\n")
    plano = (f"# {nome}\n\n{info}\n\nExportar de 1 a {total}.\n")
    if opt.loop:
        plano += f"O quadro {total+1} é uma referência para a ligação ao quadro 1.\n"
    plano += "\n| Quadros | Imagem e câmara | Movimento | Som |\n|---|---|---|---|\n"
    for ficheiro, txt in (("ESTADO.md", estado), ("PLANO.md", plano)):
        (pasta / ficheiro).write_text(txt, encoding="utf-8")
    print(pasta)


if __name__ == "__main__":
    iniciar()
