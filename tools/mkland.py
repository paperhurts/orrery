import numpy as np, base64
from global_land_mask import globe
from PIL import Image
W,H,S=1024,512,3
lon=(np.arange(W*S)+0.5)/(W*S)*360-180
lat=90-(np.arange(H*S)+0.5)/(H*S)*180
LON,LAT=np.meshgrid(lon,lat)
m=globe.is_land(LAT,LON).astype(np.float32)
m=m.reshape(H,S,W,S).mean(axis=(1,3))
bits=(m>=0.5)
Image.fromarray((bits*255).astype(np.uint8)).save('land_preview.png')
packed=np.packbits(bits.astype(np.uint8),axis=None)
open('land.b64','w').write(base64.b64encode(packed.tobytes()).decode())
print(len(packed), 'bytes', bits.mean())
