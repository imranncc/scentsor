"""Refinement on the same physical interval for every comparison."""
from .protocol import MENU,schedule
from .dynamics import integrate


def refinement():
    for i in (0,3,11,19):
        cmd=schedule('reverse')
        reference=list(integrate(MENU[i],cmd,512))
        for n in (8,16,32,64):
            current=integrate(MENU[i],cmd,n)
            err=max(abs(x-y) for row,ref in zip(current,reference)
                    for x,y in zip(row[1:],ref[1:]))
            yield i,n,err


if __name__=='__main__':
    for row in refinement():
        print(*row)
