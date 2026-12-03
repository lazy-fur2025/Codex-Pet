"""Fit approved pixels only; assembly and validation remain in the bundled tools."""
from pathlib import Path
import json
from PIL import Image
root=Path(__file__).parent
records=[]
for source in sorted((root/'frames').glob('*/*.png')):
    state=source.parent.name
    image=Image.open(source).convert('RGBA')
    # Jump's shared viewport includes the airborne excursion. Reserve that same
    # headroom for every other state, using one fixed scale across their frames.
    factor=1.0 if state=='jumping' else 0.80
    transformed=image.resize((round(192*factor),round(208*factor)),Image.Resampling.LANCZOS)
    target=Image.new('RGBA',(192,208))
    target.alpha_composite(transformed,((192-transformed.width)//2,208-transformed.height))
    destination=root/'frames-registered'/state/source.name
    destination.parent.mkdir(parents=True,exist_ok=True)
    target.save(destination)
    records.append({'state':state,'frame':source.name,'shared_scale':factor,'bbox':target.getbbox()})
(root/'qa'/'standard-registration.json').write_text(json.dumps({'method':'fixed common downscale of non-jump rows to reserve jump headroom; no per-frame fitting','frames':records},indent=2),encoding='utf-8')
