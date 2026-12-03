"""Reserve space above the standing sprite for the already drawn jump arc."""
import json
from pathlib import Path
from statistics import median

from PIL import Image

root = Path(__file__).resolve().parents[1]
original = root / "frames"
registered = root / "frames-registered"
manifest = json.loads((original / "frames-manifest.json").read_text(encoding="utf8"))


def bounds(path):
    with Image.open(path) as frame:
        return frame.getchannel("A").point(lambda a: 255 if a > 16 else 0).getbbox()


idle = bounds(original / "idle/00.png")
jump_poses = [bounds(original / f"jumping/{index}.png") for index in ("00", "04")]
ground = round(median(box[3] for box in jump_poses))
resting_height = median(box[3] - box[1] for box in jump_poses)
factor = min(1.0, (resting_height + 2) / (idle[3] - idle[1]))
rows = []
for row in manifest["rows"]:
    state = row["state"]
    scale = 1.0 if state == "jumping" else factor
    size = (round(192 * scale), round(208 * scale))
    source_paths = sorted((original / state).glob("*.png"))
    source_baseline = max(bounds(p)[3] for p in source_paths)
    # A single translation for a whole row keeps hand-drawn travel intact.
    offset_y = 0 if state == "jumping" else ground - round(source_baseline * scale)
    offset_x = (192 - size[0]) // 2
    target_folder = registered / state
    target_folder.mkdir(exist_ok=True, parents=True)
    row["frames"] = []
    for source in source_paths:
        with Image.open(source) as sprite:
            scaled = sprite.convert("RGBA").resize(size, Image.Resampling.LANCZOS)
        box = scaled.getbbox()
        if not box or box[1] + offset_y < 0 or box[3] + offset_y > 208:
            raise ValueError(f"Row registration would clip {source}")
        canvas = Image.new("RGBA", (192, 208))
        canvas.alpha_composite(scaled, (offset_x, offset_y))
        target = target_folder / source.name
        canvas.save(target)
        row["frames"].append(str(target))
    rows.append(dict(state=state, scale=scale, ground=ground, offset=[offset_x, offset_y]))
(registered / "frames-manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf8")
(root / "qa/standard-registration.json").write_text(json.dumps(rows, indent=2), encoding="utf8")
