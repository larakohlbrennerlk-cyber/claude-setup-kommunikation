#!/usr/bin/env python3
"""Baut aus einer Shotliste ein Resolve-Paket: Zeitachse (OTIO und FCP7-XML),
aufbereitete Tonspuren, Vorschau-MP4 und Kontaktbogen.

    python3 film_timeline.py bauen shotliste.json --out paket/
    python3 film_timeline.py bauen shotliste.json --out paket/ --basis "/Users/name/Movies/Projekt"
    python3 film_timeline.py kontakt shotliste.json --out kontakt.jpg

Alle Pfade in der Shotliste sind relativ zur Shotliste. Das Paket enthält
media/ mit Kopien der Clips und den aufbereiteten Tonspuren; die Zeitachse
verweist auf media/. Ohne --basis stehen dort relative Pfade, Resolve zeigt die
Clips dann offline und «Relink Media» auf den Ordner media/ verbindet sie.
Mit --basis steht der Pfad drin, unter dem das Paket auf dem Rechner mit Resolve liegt.

Format der Shotliste: siehe ../SKILL.md, Abschnitt «Shotliste».
"""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

import opentimelineio as otio

SCHRIFT = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def ff(*args):
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *args], check=True)


def dauer(pfad):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(pfad)],
        capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def lade(pfad):
    plan = json.loads(Path(pfad).read_text())
    plan["_wurzel"] = Path(pfad).resolve().parent
    plan.setdefault("fps", 25)
    plan.setdefault("format", [1920, 1080])
    return plan


def quelle(plan, rel):
    p = plan["_wurzel"] / rel
    if not p.exists():
        sys.exit(f"Datei fehlt: {p}")
    return p


def ton_aufbereiten(plan, media, laenge):
    """VO mit Tempo und Pegel, Musik auf Filmlänge mit Pegel und Ausblende.
    Beides wird fertig gerechnet, damit in Resolve nichts nachgemischt werden muss.
    Rückgabe pro Spur: (datei, [(quell_von, quell_bis, start_im_film), ...])."""
    spuren = {}
    vo = plan.get("voiceover")
    if vo:
        ziel = media / "vo.wav"
        tempo = float(vo.get("tempo", 1.0))
        ff("-i", str(quelle(plan, vo["datei"])),
           "-af", f"atempo={tempo},volume={vo.get('pegel_db', 0)}dB",
           "-ar", "48000", "-ac", "2", str(ziel))
        lang = dauer(ziel)
        # Segmente stehen in Sekunden der Originaldatei, damit sie direkt aus
        # silencedetect oder dem Transkript übernommen werden können.
        segs = vo.get("segmente") or [{"von": 0, "bis": lang * tempo, "start": vo.get("start", 0.5)}]
        stuecke = [(sg["von"] / tempo, min(sg["bis"] / tempo, lang), float(sg["start"])) for sg in segs]
        spuren["vo"] = (ziel, stuecke)
    mu = plan.get("musik")
    if mu:
        ziel = media / "musik.wav"
        start = float(mu.get("start", 0))
        lang = laenge - start
        aus = float(mu.get("ausblenden", 1.5))
        ff("-i", str(quelle(plan, mu["datei"])),
           "-af", f"atrim=0:{lang},volume={mu.get('pegel_db', -18)}dB,"
                  f"afade=t=in:d=0.3,afade=t=out:st={max(lang - aus, 0)}:d={aus}",
           "-ar", "48000", "-ac", "2", str(ziel))
        spuren["musik"] = (ziel, [(0.0, dauer(ziel), start)])
    return spuren


def ref(pfad, paket, basis, laenge_s, fps):
    rel = pfad.relative_to(paket).as_posix()
    if basis:
        b = basis.replace("\\", "/").rstrip("/")
        if b.startswith("/"):
            b = "file://" + b
        elif len(b) > 1 and b[1] == ":":  # Windows-Laufwerk
            b = "file:///" + b
        url = f"{b}/{rel}"
    else:
        url = rel
    return otio.schema.ExternalReference(
        target_url=url,
        available_range=otio.opentime.TimeRange(
            otio.opentime.RationalTime(0, fps),
            otio.opentime.RationalTime(round(laenge_s * fps), fps)))


def zeit(s, fps):
    return otio.opentime.RationalTime(round(s * fps), fps)


def zeitachse(plan, shots, spuren, paket, basis):
    fps = plan["fps"]
    tl = otio.schema.Timeline(name=plan.get("titel", "Film"))
    tl.global_start_time = zeit(3600, fps)  # 01:00:00:00 wie Resolve-Standard
    v1 = otio.schema.Track(name="V1 Clips", kind=otio.schema.TrackKind.Video)
    for s in shots:
        c = otio.schema.Clip(
            name=s["id"],
            media_reference=ref(s["_ziel"], paket, basis, s["_laenge"], fps),
            source_range=otio.opentime.TimeRange(zeit(s.get("von", 0), fps), zeit(s["dauer"], fps)))
        notiz = s.get("bewegung") or s.get("bild") or ""
        c.markers.append(otio.schema.Marker(
            name=s["id"],
            marked_range=otio.opentime.TimeRange(zeit(s.get("von", 0), fps), zeit(0, fps)),
            color=otio.schema.MarkerColor.BLUE,
            metadata={"kommentar": notiz[:240]}))
        c.metadata["film_pipeline"] = {k: s[k] for k in ("bild", "bewegung", "figur", "modell") if k in s}
        v1.append(c)
    if plan.get("kennzeichnung"):
        tl.tracks.markers.append(otio.schema.Marker(
            name=f"Kennzeichnung: {plan['kennzeichnung']}",
            marked_range=otio.opentime.TimeRange(zeit(0, fps), zeit(0, fps)),
            color=otio.schema.MarkerColor.RED))
    tl.tracks.append(v1)
    for name, spur in (("A1 Voiceover", "vo"), ("A2 Musik", "musik")):
        if spur not in spuren:
            continue
        datei, stuecke = spuren[spur]
        a = otio.schema.Track(name=name, kind=otio.schema.TrackKind.Audio)
        gesamt = dauer(datei)
        kopf = 0
        for i, (von, bis, start) in enumerate(sorted(stuecke, key=lambda x: x[2])):
            k0, k1 = round(start * fps), round((start + bis - von) * fps)
            if k0 < kopf:
                sys.exit(f"{name}: Segment {i + 1} überlappt das vorherige")
            if k0 > kopf:
                a.append(otio.schema.Gap(source_range=otio.opentime.TimeRange(
                    otio.opentime.RationalTime(0, fps), otio.opentime.RationalTime(k0 - kopf, fps))))
            a.append(otio.schema.Clip(
                name=f"{datei.stem}_{i + 1}",
                media_reference=ref(datei, paket, basis, gesamt, fps),
                source_range=otio.opentime.TimeRange(zeit(von, fps), otio.opentime.RationalTime(k1 - k0, fps))))
            kopf = k1
        tl.tracks.append(a)
    return tl


def vorschau(plan, shots, spuren, laenge, ziel):
    """Vorschau mit ffmpeg: Clips hart geschnitten, Ton gemischt, Kennzeichnung unten rechts."""
    w, h = plan["format"]
    fps = plan["fps"]
    args, filt = [], []
    for i, s in enumerate(shots):
        args += ["-ss", str(s.get("von", 0)), "-t", str(s["dauer"]), "-i", str(s["_ziel"])]
        filt.append(f"[{i}:v]scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},"
                    f"fps={fps},setsar=1,trim=duration={s['dauer']},setpts=PTS-STARTPTS[v{i}]")
    filt.append("".join(f"[v{i}]" for i in range(len(shots))) + f"concat=n={len(shots)}:v=1:a=0[vc]")
    marke = plan.get("kennzeichnung")
    if marke:
        filt.append(f"[vc]drawtext=fontfile={SCHRIFT}:text='{marke}':fontsize={h // 40}:"
                    f"fontcolor=white@0.85:x=w-tw-{w // 40}:y=h-th-{h // 30}:"
                    f"box=1:boxcolor=black@0.35:boxborderw={h // 120}[vo]")
    else:
        filt.append("[vc]null[vo]")
    n = len(shots)
    ton = []
    for spur in ("vo", "musik"):
        if spur not in spuren:
            continue
        datei, stuecke = spuren[spur]
        args += ["-i", str(datei)]
        k = len(stuecke)
        filt.append(f"[{n}:a]asplit={k}" + "".join(f"[s{spur}{j}]" for j in range(k)))
        for j, (von, bis, start) in enumerate(stuecke):
            ms = int(start * 1000)
            filt.append(f"[s{spur}{j}]atrim={von:.3f}:{bis:.3f},asetpts=PTS-STARTPTS,adelay={ms}|{ms}[a{spur}{j}]")
            ton.append(f"[a{spur}{j}]")
        n += 1
    if ton:
        filt.append("".join(ton) + f"amix=inputs={len(ton)}:normalize=0,atrim=0:{laenge}[ao]")
        mapping = ["-map", "[vo]", "-map", "[ao]", "-c:a", "aac", "-b:a", "192k"]
    else:
        mapping = ["-map", "[vo]"]
    ff(*args, "-filter_complex", ";".join(filt), *mapping,
       "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-t", str(laenge), str(ziel))


def lautheit(pfad):
    out = subprocess.run(["ffmpeg", "-nostdin", "-i", str(pfad), "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    zeile = out[out.rindex("Integrated loudness"):].splitlines()[1]
    return float(zeile.split()[1])


def lautheit_angleichen(pfad, ziel_lufs):
    """Zweiter Durchgang: messen, um die Differenz anheben oder absenken, Spitzen
    auf -1 dBFS begrenzen. Genauer als loudnorm in einem Durchgang bei kurzen Filmen."""
    ist = lautheit(pfad)
    tmp = pfad.with_name(pfad.stem + "_tmp" + pfad.suffix)
    ff("-i", str(pfad), "-c:v", "copy", "-af",
       f"volume={ziel_lufs - ist:.2f}dB,alimiter=limit=0.891:level=disabled",
       "-c:a", "aac", "-b:a", "192k", str(tmp))
    tmp.replace(pfad)
    return ist, lautheit(pfad)


def kontaktbogen(plan, shots, ziel):
    """Pro Shot Anfang, Mitte, Ende nebeneinander; eine Zeile pro Shot."""
    tmp = Path(ziel).with_suffix("")
    tmp.mkdir(parents=True, exist_ok=True)
    zeilen = []
    for s in shots:
        von, d = s.get("von", 0), s["dauer"]
        bilder = []
        for j, t in enumerate((von + 0.05, von + d / 2, von + d - 0.1)):
            b = tmp / f"{s['id']}_{j}.jpg"
            ff("-ss", f"{t:.2f}", "-i", str(s["_ziel"]), "-frames:v", "1",
               "-vf", f"scale=480:-2,drawtext=fontfile={SCHRIFT}:text='{s['id']} {t:.1f}s':"
                      "fontsize=18:fontcolor=white:box=1:boxcolor=black@0.5:x=8:y=8", str(b))
            bilder.append(b)
        z = tmp / f"{s['id']}.jpg"
        ff(*sum((["-i", str(b)] for b in bilder), []), "-filter_complex", "hstack=3", str(z))
        zeilen.append(z)
    ff(*sum((["-i", str(z)] for z in zeilen), []),
       "-filter_complex", f"vstack={len(zeilen)}" if len(zeilen) > 1 else "null", str(ziel))
    shutil.rmtree(tmp)


def bildrate(pfad):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
         "-of", "csv=p=0", str(pfad)], capture_output=True, text=True, check=True).stdout.strip()
    z, n = out.split("/")
    return float(z) / float(n)


def clips_pruefen(plan):
    shots = plan["shots"]
    for s in shots:
        s["_quelle"] = quelle(plan, s["clip"])
        s["_laenge"] = dauer(s["_quelle"])
        fps = bildrate(s["_quelle"])
        if abs(fps - plan["fps"]) > 0.01:
            print(f"  WARNUNG: {s['id']} hat {fps:g} fps, Zeitachse {plan['fps']} fps. "
                  "Resolve rechnet um; besser fps der Shotliste an die Clips anpassen.")
        if s.get("von", 0) + s["dauer"] > s["_laenge"] + 0.02:
            sys.exit(f"{s['id']}: von+dauer ({s.get('von', 0) + s['dauer']:.2f}s) länger als Clip ({s['_laenge']:.2f}s)")
    return shots


def bauen(a):
    plan = lade(a.shotliste)
    paket = Path(a.out).resolve()
    media = paket / "media"
    media.mkdir(parents=True, exist_ok=True)
    shots = clips_pruefen(plan)
    for s in shots:
        s["_ziel"] = media / f"{s['id']}{s['_quelle'].suffix}"
        shutil.copy2(s["_quelle"], s["_ziel"])
    laenge = sum(s["dauer"] for s in shots)
    spuren = ton_aufbereiten(plan, media, laenge)

    tl = zeitachse(plan, shots, spuren, paket, a.basis)
    otio.adapters.write_to_file(tl, str(paket / "timeline.otio"))
    otio.adapters.write_to_file(tl, str(paket / "timeline.xml"), adapter_name="fcp_xml")
    vorschau(plan, shots, spuren, laenge, paket / "vorschau.mp4")
    # Lautheit: -14 LUFS für Social und Web, -23 LUFS für Saal und Präsentation
    ziel_lufs = plan.get("lautheit")
    if ziel_lufs is not None and spuren:
        vorher, nachher = lautheit_angleichen(paket / "vorschau.mp4", float(ziel_lufs))
        print(f"Lautheit: {vorher:.1f} LUFS gemischt, {nachher:.1f} LUFS nach Angleichung (Ziel {ziel_lufs})")
    kontaktbogen(plan, shots, paket / "kontakt.jpg")

    print(f"Film: {laenge:.2f}s, {len(shots)} Shots, {plan['fps']} fps, {plan['format'][0]}x{plan['format'][1]}")
    warn = 0
    if "vo" in spuren:
        stuecke = sorted(spuren["vo"][1], key=lambda x: x[2])
        ende = max(start + bis - von for von, bis, start in stuecke)
        rest = laenge - ende
        for i, (von, bis, start) in enumerate(stuecke):
            print(f"  VO {i + 1}: {start:6.2f}s bis {start + bis - von:6.2f}s")
        print(f"Voiceover endet bei {ende:.2f}s, Luft am Ende {rest:.2f}s")
        if rest < 0:
            print("  WARNUNG: Voiceover läuft über das Filmende hinaus"); warn += 1
        elif rest < 0.5:
            print("  WARNUNG: weniger als 0.5s Luft nach dem Voiceover"); warn += 1
    for s in shots:
        if s["dauer"] < 1.5:
            print(f"  WARNUNG: {s['id']} kürzer als 1.5s"); warn += 1
    print(f"Paket: {paket}")
    print("  timeline.otio  timeline.xml  vorschau.mp4  kontakt.jpg  media/")
    return 1 if warn and a.streng else 0


def kontakt(a):
    plan = lade(a.shotliste)
    shots = clips_pruefen(plan)
    for s in shots:
        s["_ziel"] = s["_quelle"]
    kontaktbogen(plan, shots, Path(a.out))
    print(a.out)
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="befehl", required=True)
    b = sub.add_parser("bauen", help="Resolve-Paket bauen")
    b.add_argument("shotliste")
    b.add_argument("--out", required=True)
    b.add_argument("--basis", help="Pfad, unter dem das Paket auf dem Schnittrechner liegt")
    b.add_argument("--streng", action="store_true", help="Exit 1 bei Warnungen")
    k = sub.add_parser("kontakt", help="nur Kontaktbogen der Clips")
    k.add_argument("shotliste")
    k.add_argument("--out", required=True)
    a = p.parse_args()
    sys.exit({"bauen": bauen, "kontakt": kontakt}[a.befehl](a))


if __name__ == "__main__":
    main()
