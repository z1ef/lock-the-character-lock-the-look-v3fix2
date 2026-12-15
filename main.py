"""Lock the Character, Lock the Look (v3).

Program/v1 file channel: emits the reusable formula to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Writes only that file; the output directory itself is left untouched.
"""

import os

FORMULA = (
    "LOCK-LOOK:swap [] only.\n"
    "1 SHEET(original char):front/3-4/profile/back+6 expr(neutral/"
    "joy/sad/angry/shock/fear)+4 poses,grey bg.Anchors:face/eyes/"
    "nose/mouth,hair+hex,outfit+hex,skin hex,head:body,mark."
    "CHAR_REF:reuse only.\n"
    "2 SHOT:'[anchors],[action+expr+pose],[ECU/CU/MS/WS],[cam move],"
    "[place+time],[light],[style],16:9' NEG:'new face,hair/outfit "
    "change,extra fingers,blur' Ex:'bob #3B2A20,hoodie,star clip,"
    "waves,MS,park,flat 2D'\n"
    "3 LOCK:same model/ver/seed;ref/LoRA/adapter .70-.90;3-5s/shot;"
    "1st=prev last;wardrobe/prop/bg locked/scene;cut on action;"
    "retake=1 change.\n"
    "4 SOUND:1 voice[age/pitch/accent/150wpm];dialogue 1st;"
    "<=12w/shot,.3s gaps;lips shut b/m/p;voice -14LUFS amb-32 "
    "music-24 ducked;SFX@action.\n"
    "5 QC pass:thumbnail face/hair/outfit=sheet;hex match;hands 5 "
    "fingers;lip-sync +-2f;no flicker.Flicker:seed>deflicker>redo."
    "Upscale2x;interp 30fps if smooth.1080p H264 CRF18 AAC48k "
    "-14LUFS.\n"
    "6 FIX:drift>adapter+.05+anchors;hands>crop/hide;lip>shift "
    "+-2f;voice>redo ALL,1 preset.\n"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
