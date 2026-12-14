"""Emit the character-lock formula for the make.fun entry."""

import os

CHAR_LIMIT = 1000

# The LOCKED block is the whole trick: rewording it between shots is what
# lets the face, ribbon and outfit wander, so it stays byte-identical.

FORMULA = (
    "LOCKED (verbatim every shot): [FACE] round cheeks, amber eyes, mole "
    "under left eye; [HAIR] teal chin bob, blunt fringe, red ribbon, left; "
    "[OUTFIT] cream sweater, navy pleated skirt, loafers; [STYLE] cel "
    "shade, thin ink, warm grain. Sheet first: front/3-4/profile/back + 6 "
    "expressions, as character ref or LoRA 0.8; one seed base/scene.\n"
    "SHOT = LOCKED + [ACTION] + [CAMERA 35mm eye-level push-in] + [LIGHT "
    "golden hour left key] + [NEGATIVE outfit change, extra fingers, text]. "
    "Swap only ACTION/CAMERA/LIGHT; last frame seeds next shot; "
    "wardrobe/props/room fixed per scene; cut on motion.\n"
    "VOICE: one cloned voice (pitch +2, speed 0.95); audio first, lip-sync "
    "video to it; 0.3s gaps; ambience -24dB, music -18dB under speech; SFX "
    "only when visible.\n"
    "QC: 4 takes/shot, keep sharpest; reject ribbon flips, eye shifts, bad "
    "hands; upscale 2x, 24fps interp, deflicker; 1080p H.264 CRF16.\n"
    "FIX: drift->ref 0.9, shots <=4s; outfit morph->restate OUTFIT; sync "
    "off->slower audio; flicker->less motion + deflicker."
)


def main():
    if not 1 <= len(FORMULA) <= CHAR_LIMIT:
        raise SystemExit(f"entry length {len(FORMULA)} outside 1..{CHAR_LIMIT}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(FORMULA)
    print(f"wrote entry.txt ({len(FORMULA)} chars)")


if __name__ == "__main__":
    main()
