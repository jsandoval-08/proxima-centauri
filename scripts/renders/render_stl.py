import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from stl import mesh
BG='#0A0E1C'
def render(path, out, elev, azim, titulo, tumbar=False, maxtri=10**7, figsize=(8,6)):
    m=mesh.Mesh.from_file(path); v=m.vectors; n=m.normals
    if tumbar: v=v[...,[2,0,1]]; n=n[:,[2,0,1]]
    print(path, len(v), (v.reshape(-1,3).max(0)-v.reshape(-1,3).min(0)).round(1))
    if len(v)>maxtri:
        idx=np.random.default_rng(0).choice(len(v),maxtri,replace=False); v=v[idx]; n=n[idx]
    nn=n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
    el,az=np.radians(elev),np.radians(azim)
    cam=np.array([np.cos(el)*np.cos(az),np.cos(el)*np.sin(az),np.sin(el)])
    luz=cam*0.7+np.array([0.3,0.3,0.6]); luz/=np.linalg.norm(luz)
    s=np.clip(np.abs(nn@luz),0,1)
    base=np.array([0x3F,0xF0,0xE0])/255; dark=np.array([0x14,0x1D,0x40])/255
    col=dark[None]+(base-dark)[None]*(0.15+0.85*s[:,None]**1.2)
    fig=plt.figure(figsize=figsize,dpi=320,facecolor=BG); ax=fig.add_subplot(111,projection='3d',facecolor=BG)
    pc=Poly3DCollection(v,facecolors=col,edgecolors='none',linewidths=0); ax.add_collection3d(pc)
    p=v.reshape(-1,3); c=(p.max(0)+p.min(0))/2; r=(p.max(0)-p.min(0)).max()/2
    e=(p.max(0)-p.min(0))/2*1.02
    ax.set_xlim(c[0]-e[0],c[0]+e[0]); ax.set_ylim(c[1]-e[1],c[1]+e[1]); ax.set_zlim(c[2]-e[2],c[2]+e[2])
    ax.set_box_aspect(tuple(e)); ax.view_init(elev,azim); ax.set_axis_off()
    plt.subplots_adjust(0,0,1,1); fig.savefig(out,facecolor=BG); plt.close(fig)
    from PIL import Image
    im=Image.open(out).convert('RGB'); a=np.asarray(im).astype(int); bg=np.array([10,14,28])
    mask=np.abs(a-bg).sum(2)>30; ys,xs=np.where(mask); pad=40
    im.crop((max(xs.min()-pad,0),max(ys.min()-pad,0),min(xs.max()+pad,im.width),min(ys.max()+pad,im.height))).save(out)
if __name__=='__main__':
    D='/home/claude/stl/'
    render(D+'a0cfac97-Cohete_ProximaCentauri_v3_final.stl',D+'cohete.png',18,-60,'PC-01 · COHETE COMPLETO · 344 mm',tumbar=True,figsize=(14,6))
    render(D+'e66452c0-Ojiva_ProximaCentauri_final.stl',D+'ojiva.png',20,-60,'OJIVA ELÍPTICA · 121 mm',tumbar=True,figsize=(12,6))
    render(D+'0fafe795-Aleta_ProximaCentauri_finallll.stl',D+'aleta.png',15,-35,'ALETA · RIEL EN T',figsize=(7,6))
