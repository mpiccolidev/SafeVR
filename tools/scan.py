from pathlib import Path
from PIL import Image,ImageFilter
import random,sys
for name,suffix in [('wide','09'),('mobile','13')]:
    im=Image.open(next(Path(sys.argv[1]).glob('*10_37_'+suffix+'.png'))).convert('RGB')
    im.save('assets/'+name+'.webp',quality=94)
    edges=im.convert('L').filter(ImageFilter.FIND_EDGES)
    rng=random.Random(34)
    layer=Image.new('RGBA',im.size)
    for y in range(1,im.height-1):
        for x in range(1,im.width-1):
            r,g,b=im.getpixel((x,y))
            energy=edges.getpixel((x,y))
            gold=r>b*1.7 and g>b*1.6 and g>95

            u,v=x/im.width,y/im.height
            # Angular samples bend near the edges of the field of view.
            row=(y-im.height*.43)/(1+.32*(u-.55)**2)
            hit=abs(row/3-round(row/3))<.17
            if energy<15 and v<.15 and b>r: continue
            if rng.random()<min(.94,energy/112+hit*(.34+gold*.36)+.012):
                tint=(255,199,64) if gold else ((71,243,215) if v>.55 else (119,207,255))
                layer.putpixel((x,y),(*tint,min(255,int(64+energy*2+g*.63))))
    layer.save('assets/'+name+'-scan.webp',lossless=True)
