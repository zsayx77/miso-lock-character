import os
TEXT = """MISO LOCK (original)
1 SHEET front/side/back/3-4, 6 faces, 4 poses, palette, head=1/4 height. Anchor verbatim: 'Miso, teal bob+white streak, amber eyes, left-cheek freckle, cream overalls, red scarf, brown boots'; vary action/expression.
2 SHOT [anchor]+[action]+[camera lens/angle/move]+[set/light]+[flat2D]+[3-5s]. Neg: 'new face/hair/outfit, extra fingers, morph, flicker, duplicate'.
3 CONTINUITY same seed+ref (crop/angle); LoRA/adapter .6-.8 else char-ref .75; lock wardrobe/props/bg; last frame=next start, match eyeline/direction, cut on action.
4 SOUND voice (age/pitch/accent/pace, TTS/clone seed, -16LUFS); dialogue first, 2.5w/s, .3s pauses, mouth=phonemes, lip-check; ambience, music -12dB under speech, SFX on action.
5 FINISH edit>upscale2x>interpolate 24/30fps if judder>deflicker/denoise; drift=re-gen/inpaint anchor; colour-match; export 1080x1920/1920x1080 H.264 16Mbps AAC320k.
FIX drift>ref up, motion down; swap>anchor+neg; flicker>cfg down; voice>same seed; lip>shift 1-2f."""
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
