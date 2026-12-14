import os

ENTRY = """Miko(original):9,round face,amber eyes,black bob+red clip,teal hoodie#0E7C86,mustard shorts,sneakers,3.5 heads.
1 REF front/side/back/¾+6 expressions/poses,neutral/plain bg;paste face/hair/outfit/hex/proportions verbatim every prompt;never regen hero.
2 SHOT:"[anchors],[action+emotion],[MS/CU/wide,35mm,slow push],[soft warm window light],[flat2D,clean line,cel],16:9" NEG:"new face/hair/outfit,extra fingers,morph,blur,text"
3 HOLD seed4217,ref-image.85,LoRA/adapter"miko".75 if supported;same wardrobe/props/bg palette;3–5s shots,last frame=next first,transition:match-cut,fix eyeline/direction.
4 SOUND one voice clone(young,bright,pitch+2,speed.95);VO first,≤12 words/shot,130wpm,.3s pauses;lip-sync waveform,check m/b/p;ambience−28dB,music−18dB ducked,SFX on action.
5 QC vs ref,reject drift;inpaint face/hands,deflicker,interpolate12→24fps,upscale2× last;export1080p24 H.264 16Mbps,AAC192k,−14LUFS.
FIX drift→ref/LoRA↑motion↓;outfit→hex+seed;lips→retime VO;flicker→lock seed/light."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip()
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == ENTRY
    assert 1 <= len(back) <= 1000
    back.encode("utf-8")  # gate: entry must be valid UTF-8 text
    print(f"entry.txt: {len(back)} characters (gate 1-1000)")


if __name__ == "__main__":
    main()
