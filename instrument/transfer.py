"""After observing transfer failure, select by minimum relative separation."""
from .design import rank,slots,separation
from .protocol import MENU,COMMANDS,Segment,WIDTHS
from .dynamics import integrate


def compromise():
    normalized=[]
    for name in COMMANDS:
        board=rank(name)
        normalized.append({p:score/board[0][0] for score,p in board})
    scores=[(min(d[p] for d in normalized),p) for p in normalized[0]]
    return sorted(scores,key=lambda r:(-round(r[0],10),r[1]))


def holdout():
    # A fourth input pattern with shifted transitions and shorter final intervals.
    drive=(1,0,-1,0,0.5,-0.5,1,0,0,-1,1,0)
    intervals=tuple(Segment(w,u) for w,u in zip(reversed(WIDTHS),drive))
    traces=[list(integrate(p,intervals)) for p in MENU]
    pair=compromise()[0][1]
    result=[]
    for label,sites in [('intact',(0,1)),('erasure',(0,2)),('late',(10,11)),('balanced',pair)]:
        matrix=[tuple(t[i][j] for i,j in slots(sites)) for t in traces]
        result.append(dict(name=label,pair=sites,margin=separation(matrix,1)))
    return result


if __name__=='__main__':
    print(compromise()[:4])
    print(holdout())
