"""Render motion evidence from the encoded deliverable. No avatar pixels are drawn here."""
import itertools
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parents[1]
scripts = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(scripts))
from render_animation_previews import ROW_DURATIONS, save_preview

atlas = Image.open(root / "final/spritesheet-extended.png").convert("RGBA")
out = root / "previews"
out.mkdir(exist_ok=True)
font = ImageFont.truetype("C:/Windows/Fonts/msyh.ttc", 16)


def cell(row, column):
    x, y = column * 192, row * 208
    return atlas.crop((x, y, x + 192, y + 208))


def panel(frame, label):
    canvas = Image.new("RGB", (256, 272), "#f4f2fa")
    canvas.paste(frame, ((256 - frame.width) // 2, 44), frame)
    ImageDraw.Draw(canvas).text((16, 12), label, font=font, fill="#413454")
    return canvas


labels = dict(zip(ROW_DURATIONS, ["待机", "向右跑", "向左跑", "挥手", "跳跃", "沮丧", "等待", "思考", "检查"], strict=True))
states = {}
all_frames = []
all_times = []
for row, (state, times) in enumerate(ROW_DURATIONS.items()):
    frames = [cell(row, i) for i in range(len(times))]
    states[state] = frames
    folder = root / "qa/frames-final" / state
    folder.mkdir(parents=True, exist_ok=True)
    for index, frame in enumerate(frames):
        frame.save(folder / f"{index:02d}.png")
    all_frames.extend(panel(frame, labels[state]) for frame in frames)
    all_times.extend(times)

subprocess.run([sys.executable, str(scripts / "render_animation_previews.py"),
                "--frames-root", str(root / "qa/frames-final"), "--output-dir", str(out)], check=True)
looks = [cell(9 + i // 8, i % 8) for i in range(16)]
save_preview(looks, [160] * 16, out / "视线环绕.gif")
all_frames.extend(panel(frame, "跟随视线") for frame in looks)
all_times.extend([160] * 16)
save_preview(all_frames, all_times, out / "全部动作.gif")
sequence = ["idle", "jumping", "idle"]
save_preview(list(itertools.chain.from_iterable(states[s] for s in sequence)),
             list(itertools.chain.from_iterable(ROW_DURATIONS[s] for s in sequence)),
             out / "起跳与落地.gif")
stills = Image.new("RGB", (5 * 192, 244), "#f4f2fa")
draw = ImageDraw.Draw(stills)
samples = [(states["idle"][0], "待机"), (states["jumping"][0], "准备起跳"),
           (states["jumping"][2], "跳跃中段"), (states["jumping"][-1], "落地"),
           (states["idle"][-1], "回到待机")]
for i, (frame, label) in enumerate(samples):
    stills.paste(frame, (i * 192, 33), frame)
    draw.text((i * 192 + 12, 7), label, font=font, fill="#413454")
stills.save(out / "起落连续帧.png")
subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i",
                str(out / "全部动作.gif"), "-c:v", "libx264", "-pix_fmt", "yuv420p",
                "-movflags", "+faststart", str(out / "全部动作.mp4")], check=True)
