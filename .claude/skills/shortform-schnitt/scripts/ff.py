"""Gemeinsame Helfer: ffmpeg finden, ffprobe-Daten lesen."""
import json, os, shutil, subprocess


def ffmpeg() -> str:
    p = shutil.which("ffmpeg")
    if p:
        return p
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        raise SystemExit("ffmpeg fehlt. Installieren oder: pip install imageio-ffmpeg")


def run(args: list[str]) -> str:
    return subprocess.run(args, capture_output=True, text=True).stderr


def probe(pfad: str) -> dict:
    """Dauer, Auflösung, fps, Tonspur. Nutzt ffprobe, sonst ffmpeg -i."""
    pr = shutil.which("ffprobe")
    if pr:
        out = subprocess.run(
            [pr, "-v", "error", "-print_format", "json", "-show_format", "-show_streams", pfad],
            capture_output=True, text=True).stdout
        d = json.loads(out)
        v = next((s for s in d["streams"] if s["codec_type"] == "video"), {})
        a = next((s for s in d["streams"] if s["codec_type"] == "audio"), None)
        num, den = (v.get("r_frame_rate") or "0/1").split("/")
        return {
            "datei": os.path.basename(pfad),
            "dauer": round(float(d["format"]["duration"]), 3),
            "breite": v.get("width"), "hoehe": v.get("height"),
            "fps": round(float(num) / float(den or 1), 3),
            "ton": bool(a),
        }
    err = run([ffmpeg(), "-hide_banner", "-i", pfad])
    import re
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", err)
    dauer = int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3]) if m else 0.0
    g = re.search(r"(\d{2,5})x(\d{2,5})", err)
    f = re.search(r"([\d.]+) fps", err)
    return {
        "datei": os.path.basename(pfad), "dauer": round(dauer, 3),
        "breite": int(g[1]) if g else None, "hoehe": int(g[2]) if g else None,
        "fps": float(f[1]) if f else None, "ton": "Audio:" in err,
    }
