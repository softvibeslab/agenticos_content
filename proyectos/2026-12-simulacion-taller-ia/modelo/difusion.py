import json, math, random, statistics as st, datetime as dt, sys
random.seed(7)
E=json.load(open(sys.argv[1]))
START=dt.date(2026,12,16)
HOL=(dt.date(2026,12,20),dt.date(2027,1,6))
CH={ # reach rate per post (of audience), registration prob of a reached person
 'instagram':((0.03,0.10),(0.002,0.006),'seguidores_instagram'),
 'tiktok':((0.05,0.20),(0.001,0.004),'seguidores_tiktok'),
 'facebook':((0.012,0.04),(0.002,0.006),'seguidores_facebook'),
 'linkedin':((0.03,0.08),(0.004,0.010),'seguidores_linkedin'),
 'whatsapp_estados':((0.15,0.35),(0.008,0.025),'contactos_whatsapp'),
 'whatsapp_grupos':((0.25,0.50),(0.005,0.020),'miembros_grupos_whatsapp'),
}
BUY={ # asistir si registrado, programa, app (de compradores.md)
 'bienes_raices':(0.50,0.10,0.25),'bienestar':(0.55,0.06,0.20),'eventos':(0.35,0.05,0.25),
 'emprendedores':(0.65,0.12,0.18),'comercio_local':(0.35,0.03,0.12),'empleados':(0.60,0.06,0.15)}
NICHOS=list(BUY)
def showup_date_factor(d):
    if HOL[0]<=d<=HOL[1]: return 0.6
    if d<=dt.date(2027,1,9): return 0.85   # primera semana de regreso
    return 1.0
def day_weight(d): return 0.45 if HOL[0]<=d<=HOL[1] else 1.0
def u(a): return random.uniform(*a)
def run(event, kit=False):
    T=(event-START).days
    regs={n:0.0 for n in NICHOS}; regs_old={n:0.0 for n in NICHOS}; active=0; posts_total=0
    for e in E:
        pa=min(0.9,e['se_activa']+(0.15 if kit else 0))
        if random.random()>pa: continue
        active+=1
        lam=e['intensidad']*(1.5 if kit else 1.0)
        scale=(1-math.exp(-T/14))/(1-math.exp(-21/14))
        n=sum(1 for _ in range(50) if random.random()<min(1,lam*scale/50))
        posts_total+=n
        f=max(0.15,min(2.0,e['encaje_audiencia']*e['confianza_audiencia']/0.3))*(1.2 if kit else 1.0)
        # dias de cada publicacion, con decaimiento
        days=[]
        for _ in range(n):
            while True:
                t=random.expovariate(1/14)
                if t<T: break
            days.append(START+dt.timedelta(days=int(t)))
        ch=e['canal_principal']; reds=e['redes']
        for d in days:
            w=day_weight(d)*(1.3 if (event-d).days<=7 else 1.0)
            chans=[ch]
            if ch!='whatsapp_estados' and reds['contactos_whatsapp']>0 and random.random()<0.5: chans.append('whatsapp_estados')
            for c in chans:
                if c=='whatsapp_directo':
                    m=u((8,25)); r=m*0.9*u((0.10,0.25))*f*w
                else:
                    (ra,pa_,key)=CH[c]; A=reds[key]
                    r=A*u(ra)*u(pa_)*f*w
                # nicho del registrado
                for _ in range(1):
                    k=r
                    own=0.7*k; other=0.3*k
                    regs[e['nicho']]+=own
                    for nn in NICHOS: regs[nn]+=other/6
                    if (event-d).days>21:
                        regs_old[e['nicho']]+=own
                        for nn in NICHOS: regs_old[nn]+=other/6
    total_regs=sum(regs.values())*1.1   # boca a boca de segundo grado (+10 %)
    sf=showup_date_factor(event)
    att=0; prog=0; app=0
    for nn in NICHOS:
        rg=regs[nn]*1.1; old=regs_old[nn]*1.1
        a=(rg-old)*BUY[nn][0]*sf + old*BUY[nn][0]*sf*0.85
        att+=a; prog+=a*BUY[nn][1]; app+=a*BUY[nn][2]
    return dict(activos=active,posts=posts_total,registros=total_regs,asistentes=att,programa=prog,app=app)
def summarize(event,kit,N=4000):
    R=[run(event,kit) for _ in range(N)]
    out={}
    for k in R[0]:
        v=sorted(r[k] for r in R)
        out[k]=(v[int(.1*N)],st.median(v),v[int(.9*N)])
    return out
dates=[dt.date(2026,12,22),dt.date(2027,1,5),dt.date(2027,1,12),dt.date(2027,1,14),dt.date(2027,1,19),dt.date(2027,1,21),dt.date(2027,1,26)]
res={}
for kit in (False,True):
    for d in dates:
        s=summarize(d,kit); res[f"{d}|{'kit' if kit else 'base'}"]=s
        print(d.strftime('%a %d %b'), 'kit ' if kit else 'base', ' '.join(f"{k}={s[k][0]:.0f}/{s[k][1]:.0f}/{s[k][2]:.0f}" if k not in('programa','app') else f"{k}={s[k][0]:.1f}/{s[k][1]:.1f}/{s[k][2]:.1f}" for k in s))
json.dump({k:{kk:list(vv) for kk,vv in v.items()} for k,v in res.items()},open(sys.argv[2],'w'),indent=1)
