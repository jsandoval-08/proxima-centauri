import csv, sys, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
rows=list(csv.reader(open(sys.argv[1],encoding='utf-8-sig')))
t=np.array([float(r[17]) for r in rows[1:] if len(r)>19 and r[17]]); f=np.array([float(r[19]) for r in rows[1:] if len(r)>19 and r[17]])
i0=np.argmax(f>0.5); t0=t[i0]
ip=np.argmax(f); print('ignicion',t0,'pico',f[ip],t[ip]-t0)
# buscar pico de eyección después de 2 s
m=(t>t0+2); ie=np.where(m)[0][np.argmax(np.abs(f[m]))]; print('eyeccion', t[ie]-t0, f[ie])
C='#3FF0E0'; V='#7B3CFF'; BG='#0A0E1C'; G='#23346A'
plt.rcParams.update({'font.family':'monospace','text.color':'white','axes.labelcolor':'white','xtick.color':'white','ytick.color':'white'})
fig,ax=plt.subplots(figsize=(10,5),dpi=200,facecolor=BG); ax.set_facecolor('#141D40')
ax.plot(t-t0,f,color=C,lw=1.6)
for s in ax.spines.values(): s.set_color(G)
ax.grid(color=G,lw=0.8); ax.set_xlim(-1,t[-1]-t0); ax.set_xlabel('t desde la ignición (s)'); ax.set_ylabel('Fuerza (N)')
ax.axvline(1.03,color=V,ls='--',lw=1); ax.text(1.12,11.5,'fin del empuje · 1.03 s',color=V,fontsize=9)
ax.axvline(t[ie]-t0,color=V,ls='--',lw=1); ax.text(t[ie]-t0+0.1,9.5,f'eyección · {t[ie]-t0:.2f} s',color=V,fontsize=9)
ax.annotate(f'pico {f[ip]:.2f} N',(t[ip]-t0,f[ip]),xytext=(1.6,13),color=C,fontsize=9,arrowprops=dict(arrowstyle='-',color=C,lw=0.8))
ax.set_title('PRUEBA ESTÁTICA · ESTES A10-3T · PASCO 100 Hz · DATOS CRUDOS (RUN 5)',color=C,fontsize=10,loc='left')
plt.tight_layout(); fig.savefig(sys.argv[2],facecolor=BG)
