"""Valida o ficheiro entregue sem o modificar. Requer ffprobe e ffmpeg."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import shutil
import subprocess as sp


def check():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("projeto", type=Path)
    p.add_argument("video", type=Path)
    opt = p.parse_args()
    exe, probe = shutil.which("ffmpeg"), shutil.which("ffprobe")
    if not (exe and probe):
        p.error("Falta FFmpeg ou ffprobe.")
    path = opt.video.resolve(strict=True)
    if not path.is_file():
        p.error("Indica um ficheiro local.")
    cfg = json.loads((opt.projeto / "video.json").read_text(encoding="utf-8-sig"))
    streams = json.loads(sp.check_output([probe, "-v", "error", "-show_streams", "-show_format",
                                          "-of", "json", str(path)]))
    vs = [s for s in streams["streams"] if s["codec_type"] == "video"
          and not s.get("disposition", {}).get("attached_pic", 0)]
    sounds = [s for s in streams["streams"] if s["codec_type"] == "audio"]
    if len(vs) != 1:
        p.error("O filme deve ter uma pista de vídeo.")
    v = vs[0]
    fps = Fraction(str(cfg["fps"]))
    n = cfg["quadros"]
    sec = float(n/fps)
    failures = []
    def test(name, passed):
        if not passed:
            failures.append(name)
    test("resolução", (v["width"], v["height"]) == (cfg["largura"], cfg["altura"]))
    rate = v.get("avg_frame_rate")
    test("fps", rate not in (None, "0/0") and abs(float(Fraction(rate)-fps)) < .001)
    duration = v.get("duration", streams["format"].get("duration"))
    test("duração", duration not in (None, "N/A") and abs(float(duration)-sec) <= .51/float(fps))
    test("presença de áudio", bool(sounds) == (cfg["som"] != "silencio"))
    for s in sounds:
        if s.get("duration") not in (None, "N/A"):
            test("duração de áudio", abs(float(s["duration"])-sec) <= max(.05, 1/float(fps)))
    cmd = [exe, "-nostdin", "-v", "error", "-xerror", "-threads", "4", "-i", str(path),
           "-map", f"0:{v['index']}", "-vf", "scale=96:54:flags=area,format=gray",
           "-fps_mode", "passthrough", "-f", "rawvideo", "pipe:1"]
    if sounds:
        cmd += ["-map", "0:a", "-f", "null", "-"]
    first, last = [], []
    count = 0
    size = 96*54
    with sp.Popen(cmd, stdout=sp.PIPE) as proc:
        while True:
            frame = proc.stdout.read(size)
            if not frame:
                break
            if len(frame) != size:
                failures.append("fotograma incompleto")
                break
            if count < 2:
                first.append(frame)
            last = (last + [frame])[-2:]
            count += 1
        proc.stdout.close()
        test("descodificação", proc.wait() == 0)
    test("número de fotogramas", count == n)
    result = dict(ficheiro=path.name, largura=v["width"], altura=v["height"], fps=rate,
                  segundos=duration, descodificados=count, audio=len(sounds), erros=failures)
    if cfg["loop"] and count >= 4:
        def diff(a, b):
            return round(sum(abs(x-y) for x,y in zip(a,b))/size, 4)
        d = [diff(*last), diff(last[-1], first[0]), diff(*first)]
        result["diferencas_antes_juncao_depois"] = d
        if d[1] > 4*max(.5, d[0], d[2]):
            result["aviso"] = "Rever a ligação visual do último ao primeiro fotograma."
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(check())
