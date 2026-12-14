import os
from pathlib import Path

TEXT = """LOCK-THE-LOOK
1 SHEET: front/side/3-4 + expressions/poses. Anchors verbatim in every prompt: [face round, freckles, gap tooth][hair black bob, red clip][mustard hoodie, teal skirt][palette #E8A317/#0F766E][head:body 1:4].
2 SHOT: '[ANCHORS], [ACTION], [CAMERA medium, slow push-in], [LIGHT warm window], [STYLE flat 2D, thick outline] --seed FIXED --ref sheet.png' Negative: extra fingers, outfit/hair change, text, watermark.
3 CONTINUITY: same seed+ref; LoRA/adapter 0.7 if supported; lock wardrobe/props; reuse background plates; cut on action, match eyeline/direction.
4 SOUND: one voice [age/timbre/accent/pace], same clone every scene; record dialogue first, time shots to lines, lip-sync to waveform; ambience low, music -18dB, SFX only on action.
5 FINISH: upscale 2x, interpolate 24fps, deflicker; QC face/hands/outfit per shot, redo drifted frames only; export 1080p H.264, -14 LUFS.
FIX: drift->raise ref strength; flicker->lock seed/light; bad lips->shorten line, re-sync."""


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
