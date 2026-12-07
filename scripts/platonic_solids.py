import math, itertools, re, sys
phi=(1+5**.5)/2; ip=1/phi
def perms_signs(base):
    out=set()
    for sx in (1,-1):
        for sy in (1,-1):
            for sz in (1,-1):
                out.add((base[0]*sx,base[1]*sy,base[2]*sz))
    return out
def cyc(v): return [v,(v[1],v[2],v[0]),(v[2],v[0],v[1])]
S={}
S['TETRAEDRO']=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
S['HEXAEDRO']=list(perms_signs((1,1,1)))
S['OCTAEDRO']=[p for v in cyc((1,0,0)) for p in perms_signs(v)]
S['DODECAEDRO']=list(perms_signs((1,1,1)))+[p for v in cyc((0,ip,phi)) for p in perms_signs(v)]
S['ICOSAEDRO']=[p for v in cyc((0,1,phi)) for p in perms_signs(v)]
def norm(vs):
    vs=sorted(set(vs)); r=max(math.sqrt(sum(c*c for c in v)) for v in vs)
    return [tuple(c/r for c in v) for v in vs]
def edges(vs):
    d=lambda a,b: math.dist(a,b)
    m=min(d(a,b) for a,b in itertools.combinations(vs,2))
    return [(i,j) for (i,a),(j,b) in itertools.combinations(enumerate(vs),2) if abs(d(a,b)-m)<1e-6]
CX,CY,R=900,280,165; N=60; TILT=math.radians(22)
def proj(v,t):
    x,y,z=v
    c,s=math.cos(t),math.sin(t); x,z=x*c+z*s,-x*s+z*c           # giro en Y
    c,s=math.cos(TILT),math.sin(TILT); y,z=y*c-z*s,y*s+z*c       # inclinación en X
    k=3.2/(3.2-z*0.6)                                            # perspectiva leve
    return CX+x*R*k, CY-y*R*k
def frame(vs,es,t):
    P=[proj(v,t) for v in vs]
    return ''.join(f'M{P[i][0]:.1f} {P[i][1]:.1f}L{P[j][0]:.1f} {P[j][1]:.1f}' for i,j in es)
names=list(S); T=len(names)*4; f=0.025
out=[]
for k,name in enumerate(names):
    vs=norm(S[name]); es=edges(vs)
    frames=[frame(vs,es,2*math.pi*n/N) for n in range(N+1)]
    s,e=k/len(names),(k+1)/len(names)
    kt=f'0;{s:.3f};{s+f:.3f};{e-f:.3f};{e:.3f};1'
    op=f'<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" keyTimes="{kt}" values="0;0;1;1;0;0"/>'
    out.append(f'''    <g opacity="0">{op}
      <path d="{frames[0]}"><animate attributeName="d" dur="9s" repeatCount="indefinite" values="{';'.join(frames)}"/></path>
    </g>''')
    out.append(f'''    <text x="900" y="470" class="t" font-size="16" font-weight="700" letter-spacing="4" fill="#9db0ff" text-anchor="middle" opacity="0">{name}{op}</text>''')
    print(name, len(vs), 'vértices', len(es), 'aristas', file=sys.stderr)
print('\n'.join(out))
