# Lock the Character, Lock the Look

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/Angga-Nugraha/u-jackxyz72-lock-the-character-lock-the-look-5384e976/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/Angga-Nugraha/u-jackxyz72-lock-the-character-lock-the-look-5384e976/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

## About

One reusable AI video formula (988 characters) that keeps an original animated character, Miko, recognizable across scenes, shots, expressions and poses with a constant voice: reference sheet and identity anchors, a shot prompt template with negative prompt, continuity rules (seed, reference image, LoRA/adapter, wardrobe/props/background, transitions), sound and lip-sync defaults, QC/export settings, and a troubleshooting checklist. `main.py` (stdlib only) writes the entry to `entry.txt` in `MAKEFUN_OUTPUT_DIR` or `/output`.

## Entry

Miko(original):9,round face,amber eyes,black bob+red clip,teal hoodie#0E7C86,mustard shorts,sneakers,3.5 heads.
1 REF front/side/back/¾+6 expressions/poses,neutral/plain bg;paste face/hair/outfit/hex/proportions verbatim every prompt;never regen hero.
2 SHOT:"[anchors],[action+emotion],[MS/CU/wide,35mm,slow push],[soft warm window light],[flat2D,clean line,cel],16:9" NEG:"new face/hair/outfit,extra fingers,morph,blur,text"
3 HOLD seed4217,ref-image.85,LoRA/adapter"miko".75 if supported;same wardrobe/props/bg palette;3–5s shots,last frame=next first,transition:match-cut,fix eyeline/direction.
4 SOUND one voice clone(young,bright,pitch+2,speed.95);VO first,≤12 words/shot,130wpm,.3s pauses;lip-sync waveform,check m/b/p;ambience−28dB,music−18dB ducked,SFX on action.
5 QC vs ref,reject drift;inpaint face/hands,deflicker,interpolate12→24fps,upscale2× last;export1080p24 H.264 16Mbps,AAC192k,−14LUFS.
FIX drift→ref/LoRA↑motion↓;outfit→hex+seed;lips→retime VO;flicker→lock seed/light.
