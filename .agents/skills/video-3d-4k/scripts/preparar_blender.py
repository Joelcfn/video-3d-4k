"""Prepara uma base ou uma cópia da cena. Executar no Blender em segundo plano."""
import argparse
import json
from fractions import Fraction
from pathlib import Path
import sys
import bpy


def main():
    if not bpy.app.background or "--" not in sys.argv:
        raise RuntimeError("Executa no Blender em segundo plano com -- e a pasta do projeto.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pasta", type=Path)
    parser.add_argument("--nova", action="store_true", help="Base vazia, sem ficheiro de entrada")
    parser.add_argument("--cena", help="Nome exato da cena 3D de origem")
    opts = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    root = opts.pasta.expanduser().resolve()
    cfg = json.loads((root/"video.json").read_text(encoding="utf-8-sig"))
    fps = Fraction(str(cfg["fps"]))
    n = cfg["quadros"]
    if fps <= 0 or n < 1:
        raise ValueError("Configuração temporal inválida")
    if opts.nova:
        if bpy.data.filepath or opts.cena:
            raise ValueError("Para --nova, usa --factory-startup sem abrir outro projeto.")
        bpy.ops.wm.read_factory_settings(use_empty=True)
        s = bpy.context.scene
        s.name = "01 | Animação"
        s.frame_start = 1
        s.frame_end = n
        s.render.fps = max(1, round(float(fps)))
        s.render.fps_base = s.render.fps/float(fps)
        if cfg["loop"]:
            s.timeline_markers.new("Regresso ao início | não exportar", frame=n+1)
    else:
        if not bpy.data.filepath:
            raise ValueError("Indica um ficheiro .blend ou usa --nova.")
        s = bpy.data.scenes[opts.cena] if opts.cena else bpy.context.scene
        bpy.context.window.scene = s
        if s.sequence_editor and s.render.use_sequencer and len(s.sequence_editor.strips):
            raise ValueError("Esta cena usa o editor de vídeo. Escolhe a cena 3D para renderizar a geometria.")
        if not s.camera:
            raise ValueError("A cena escolhida precisa de uma câmara.")
        if s.frame_end-s.frame_start+1 != n or abs(s.render.fps/s.render.fps_base-float(fps)) > .001:
            raise ValueError("O tempo da origem difere do plano. Revê o plano ou reanima numa cópia.")
    r = s.render
    r.resolution_x = cfg["largura"]
    r.resolution_y = cfg["altura"]
    r.resolution_percentage = 100
    r.pixel_aspect_x = r.pixel_aspect_y = 1
    r.use_border = False
    s.frame_step = 1
    s.use_preview_range = False
    if (r.resolution_x, r.resolution_y) != (cfg["largura"], cfg["altura"]) or s.frame_end-s.frame_start+1 != n:
        raise ValueError("O Blender não aceitou as dimensões ou os limites de tempo pedidos.")
    s.frame_set(s.frame_start)
    r.image_settings.file_format = "PNG"
    r.image_settings.color_mode = "RGB"
    r.image_settings.color_depth = "8"
    r.use_file_extension = True
    r.use_overwrite = False
    r.use_placeholder = False
    for sub in ("quadros","blender"):
        path = (root/sub).resolve()
        if path.parent != root or not path.is_dir():
            raise ValueError("Confere as pastas locais do projeto.")
    for i in range(1,10000):
        rev = f"v{i:03d}"
        target = root/"blender"/(rev+".blend")
        if target.exists():
            continue
        dest = root/"quadros"/rev
        try:
            dest.mkdir()
            break
        except FileExistsError:
            continue
    else:
        raise RuntimeError("Não há número de revisão livre.")
    r.filepath = str(dest/"####")
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(target), relative_remap=True, compress=True)
    if not target.is_file() or Path(bpy.path.abspath(r.filepath)).parent.resolve() != dest:
        raise RuntimeError("Confere a pasta de saída antes de renderizar.")
    print("Preparado", target, s.name, n, r.resolution_x, r.resolution_y)


if __name__ == "__main__":
    main()
