"""Render proof from the exact final atlas; does not change artwork or validation."""
from pathlib import Path
import sys, json, subprocess
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).parent
SCRIPTS=Path(r"C:\Users\Lazy_furry\.codex\plugins\cache\openai-curated-remote\work-pets\0.1.6\skills\create-pet\scripts")
sys.path.insert(0,str(SCRIPTS))
from render_animation_previews import ROW_DURATIONS,save_preview
atlas=Image.open(ROOT/'final/spritesheet-extended.png').convert('RGBA')
out=ROOT/'previews';out.mkdir(exist_ok=True)
font=ImageFont.truetype(r'C:\Windows\Fonts\msyh.ttc',16)
states=list(ROW_DURATIONS)
labels=['待机','向右跑','向左跑','挥爪','跳跃','垂耳','抱臂等待','工作','托腮检查']
def cell(row,col): return atlas.crop((col*192,row*208,(col+1)*192,(row+1)*208))
rows={s:[cell(i,c) for c in range(len(ROW_DURATIONS[s]))] for i,s in enumerate(states)}
# Final-byte frames for the official per-state preview renderer.
for s,frames in rows.items():
    d=ROOT/'frames-final'/s;d.mkdir(parents=True,exist_ok=True)
    for i,im in enumerate(frames):im.save(d/f'{i:02d}.png')
subprocess.run([sys.executable,str(SCRIPTS/'render_animation_previews.py'),'--frames-root',str(ROOT/'frames-final'),'--output-dir',str(out)],check=True,capture_output=True)
def label_frame(im,label):
    bg=Image.new('RGB',(384,448),'#f4f1fa')
    bg.paste(im.resize((384,416),Image.Resampling.LANCZOS),(0,32),im.resize((384,416),Image.Resampling.LANCZOS))
    ImageDraw.Draw(bg).text((16,8),label,font=font,fill='#4b3768')
    return bg
allims=[];dur=[]
for s,label in zip(states,labels):
    for rep in range(2):
        for j,im in enumerate(rows[s]):
            allims.append(label_frame(im,label));dur.append(ROW_DURATIONS[s][j])
save_preview(allims,dur,out/'全部动作.gif')
look=[cell(9+i//8,i%8) for i in range(16)]
save_preview(look,[160]*16,out/'视线环绕.gif')
transition=rows['idle']+rows['jumping']+rows['idle']
save_preview(transition,ROW_DURATIONS['idle']+ROW_DURATIONS['jumping']+ROW_DURATIONS['idle'],out/'待机-跳跃-待机.gif')
stills=Image.new('RGB',(5*192,240),'#f4f1fa')
samples=[(rows['idle'][0],'待机'),(rows['jumping'][0],'准备起跳'),(rows['jumping'][2],'最高点'),(rows['jumping'][4],'落地'),(rows['idle'][0],'回到待机')]
for i,(im,label) in enumerate(samples):
    stills.paste(im,(i*192,32),im);ImageDraw.Draw(stills).text((i*192+12,8),label,font=font,fill='#4b3768')
stills.save(out/'起落连续帧.png')
sys.path.insert(0,str(ROOT/'tools-deps'))
import imageio_ffmpeg
writer=imageio_ffmpeg.write_frames(str(out/'全部动作.mp4'),(384,448),fps=50,codec='libx264',pix_fmt_in='rgb24',pix_fmt_out='yuv420p',output_params=['-movflags','+faststart'],ffmpeg_log_level='error')
writer.send(None)
for im,ms in zip(allims,dur):
    for _ in range(round(ms/20)): writer.send(im.tobytes())
writer.close()
cards=''.join(f'<section><h2>{label}</h2><img src="{s}.gif" width="192" height="208"></section>' for s,label in zip(states,labels))
html='<!doctype html><html lang="zh"><meta charset="utf-8"><title>世儿 · 动画预览</title><style>body{font:16px system-ui;background:#f4f1fa;color:#3f3059;margin:32px}main{display:grid;grid-template-columns:repeat(5,210px);gap:14px}section{background:white;border-radius:14px;padding:8px}h2{font-size:16px;margin:8px}img{object-fit:contain}</style><h1>世儿 · 动画预览</h1><main>'+cards+'<section><h2>视线环绕</h2><img src="视线环绕.gif"></section></main><h2>待机 → 跳跃 → 待机</h2><img src="待机-跳跃-待机.gif"><p><a href="全部动作.mp4">播放完整视频</a></p></html>'
(out/'预览.html').write_text(html,encoding='utf-8')
print(json.dumps({'previews':str(out),'atlas_bytes':(ROOT/'final/spritesheet-extended.png').stat().st_size},ensure_ascii=False))

