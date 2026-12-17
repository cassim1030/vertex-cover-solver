import os,sys
sys.setrecursionlimit(10000)

def bip_cover(adj,verts):
    color={}
    for s in verts:
        if s in color: continue
        color[s]=0; stack=[s]
        while stack:
            u=stack.pop()
            a=adj[u]
            while a:
                l=a&-a; v=l.bit_length()-1; a^=l
                if v in color:
                    if color[v]==color[u]: return -1
                else:
                    color[v]=color[u]^1; stack.append(v)
    left=[v for v in verts if color[v]==0]
    match_r={}
    def try_k(u,seen):
        a=adj[u]
        while a:
            l=a&-a; v=l.bit_length()-1; a^=l
            if v in seen: continue
            seen.add(v)
            if v not in match_r or try_k(match_r[v],seen):
                match_r[v]=u; return True
        return False
    left.sort(key=lambda u:adj[u].bit_count())
    m=0
    for u in left:
        if try_k(u,set()): m+=1
    return m

def vc_branch(adj,mask):
    best=0; mm=mask; a2=adj
    while True:
        bv=-1; bd=0; x=mm
        while x:
            l=x&-x; v=l.bit_length()-1; x^=l
            d=(a2[v]&mm).bit_count()
            if d>bd: bd=d; bv=v
        if bd==0: break
        best+=1; mm&=~(1<<bv)
    seen={}
    def rec(mask,cost):
        nonlocal best
        while True:
            x=mask; leaf_w=-1; iso=0; has=False
            while x:
                l=x&-x; v=l.bit_length()-1; x^=l
                nb=a2[v]&mask; d=nb.bit_count()
                if d==0: iso|=l
                elif d==1: leaf_w=nb.bit_length()-1; has=True; break
            if iso: mask&=~iso; continue
            if has:
                cost+=1; mask&=~(1<<leaf_w); continue
            break
        if not mask:
            if cost<best: best=cost
            return
        if cost>=best: return
        prev=seen.get(mask)
        if prev is not None and prev<=cost: return
        seen[mask]=cost
        used=0; lb=0; bv=-1; bd=-1; x=mask
        while x:
            l=x&-x; v=l.bit_length()-1; x^=l
            nb=a2[v]&mask; d=nb.bit_count()
            if d>bd: bd=d; bv=v
            if not (used>>v)&1:
                cand=nb&~used
                if cand:
                    u=(cand&-cand).bit_length()-1
                    used|=(1<<v)|(1<<u); lb+=1
        if cost+lb>=best: return
        rec(mask&~(1<<bv),cost+1)
        nb=a2[bv]&mask
        rec(mask&~nb&~(1<<bv),cost+nb.bit_count())
    rec(mask,0)
    return best

def mis_tomita(adj,verts):
    n=len(verts); idx={v:i for i,v in enumerate(verts)}
    full=(1<<n)-1; cadj=[0]*n
    for v in verts:
        i=idx[v]; nb=0; a=adj[v]
        while a:
            l=a&-a; u=l.bit_length()-1; a^=l
            if u in idx: nb|=1<<idx[u]
        cadj[i]=full&~nb&~(1<<i)
    best=0
    order=sorted(range(n),key=lambda i:-cadj[i].bit_count())
    for s in order[:min(n,8)]:
        cand=cadj[s]; size=1
        while cand:
            bv=-1; bd=-1; x=cand
            while x:
                l=x&-x; v=l.bit_length()-1; x^=l
                d=(cadj[v]&cand).bit_count()
                if d>bd: bd=d; bv=v
            size+=1; cand&=cadj[bv]
        if size>best: best=size
    def color_sort(P):
        order=[]; colors=[]; uncolored=P[:]; color=0
        while uncolored:
            color+=1; avail=uncolored[:]; uncolored=[]
            while avail:
                v=avail.pop()
                order.append(v); colors.append(color)
                nb=cadj[v]
                nxt=[]
                for u in avail:
                    if (nb>>u)&1: nxt.append(u)
                    else: uncolored.append(u)
                avail=nxt
        return order,colors
    def expand(depth,P,colors):
        nonlocal best
        for i in range(len(P)-1,-1,-1):
            if depth+colors[i]<=best: return
            v=P[i]; nb=cadj[v]
            newP=[u for u in P[:i] if (nb>>u)&1]
            if newP:
                o,c=color_sort(newP)
                expand(depth+1,o,c)
            elif depth+1>best:
                best=depth+1
    P,c=color_sort(order)
    expand(0,P,c)
    return n-best

def solve_one(n,adj):
    active=0
    for v in range(n):
        if adj[v]: active|=1<<v
    total=0; rest=active
    while rest:
        s=(rest&-rest).bit_length()-1
        comp=0; stack=[s]; comp|=1<<s
        while stack:
            u=stack.pop(); nb=adj[u]&active&~comp
            while nb:
                l=nb&-nb; v=l.bit_length()-1; nb^=l
                comp|=l; stack.append(v)
        rest&=~comp
        verts=[]; x=comp
        while x:
            l=x&-x; verts.append(l.bit_length()-1); x^=l
        if len(verts)==2:
            total+=1; continue
        b=bip_cover(adj,verts)
        if b>=0:
            total+=b; continue
        edges=sum(adj[v].bit_count() for v in verts)//2
        if edges*2>len(verts)*(len(verts)-1)//2:
            total+=mis_tomita(adj,verts)
        else:
            total+=vc_branch(adj,comp)
    return total

def main():
    idir=os.environ.get('MAKEFUN_INPUT_DIR','/input')
    odir=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
    inp=os.listdir(idir)[0]
    with open(os.path.join(idir,inp),'rb') as f: data=f.read()
    nums=list(map(int,data.split()))
    if not nums: return
    t=nums[0]; p=1; out=[]
    for _ in range(t):
        n=nums[p]; m=nums[p+1]; p+=2
        adj=[0]*n
        for i in range(m):
            u=nums[p]; v=nums[p+1]; p+=2
            if u!=v:
                adj[u]|=1<<v; adj[v]|=1<<u
        out.append(str(solve_one(n,adj)))
    os.makedirs(odir,exist_ok=True)
    with open(os.path.join(odir,inp[:-3]+'.out'),'w') as f:
        f.write('\n'.join(out)+'\n')
main()
